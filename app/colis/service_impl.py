from datetime import datetime, timezone

from app.clients.service import ClientService
from app.colis.exceptions import (
    AffectationInterdite,
    AucuneAffectation,
    ColisDejaAffecte,
    ColisIntrouvable,
    LivreurHorsZone,
    LivreurNonAssigne,
    PreuveManquante,
    TransitionInvalide,
)
from app.colis.exceptions import FichierInvalide, PreuveHorsTransit, SuppressionInterdite
from app.core.storage import (
    MAX_PREUVE_OCTETS,
    detecter_extension,
    enregistrer_fichier,
    supprimer_fichier,
)
from app.colis.mapper import to_detail, to_entity, to_suivi
from app.colis.models import Colis, HistoriqueLivraison, Statut
from app.colis.repository import ColisRepository
from app.colis.schemas import (
    ColisCreate,
    ColisDetailResponse,
    ColisResponse,
    ColisUpdate,
    FiltresColis,
    HistoriqueResponse,
    SuiviResponse,
)
from app.colis.service import ColisService
from app.destinataires.service import DestinataireService
from app.livreurs.service import LivreurService
from app.zones.service import ZoneService

from app.colis.exceptions import ColisLivreNonModifiable, ModificationInterdite
from app.colis.mapper import to_response
from app.colis.schemas import ColisResponse, ColisUpdate, FiltresColis
from app.core.pagination import Page, PageParams, build_page



ORDRE_STATUTS = [
    Statut.CREE,
    Statut.COLLECTE,
    Statut.EN_STOCK,
    Statut.EN_TRANSIT,
    Statut.LIVRE,
]
STATUTS_AFFECTABLES = {Statut.CREE, Statut.COLLECTE, Statut.EN_STOCK}


def statut_suivant(statut: Statut) -> Statut | None:
    i = ORDRE_STATUTS.index(statut)
    return ORDRE_STATUTS[i + 1] if i + 1 < len(ORDRE_STATUTS) else None


def generer_numero_suivi(colis_id: int) -> str:
    annee = datetime.now(timezone.utc).year
    return f"SL-{annee}-{colis_id:06d}"


class ColisServiceImpl(ColisService):
    def __init__(
        self,
        repo: ColisRepository,
        client_service: ClientService,
        destinataire_service: DestinataireService,
        zone_service: ZoneService,
        livreur_service: LivreurService,
    ):
        self.repo = repo
        self.client_service = client_service
        self.destinataire_service = destinataire_service
        self.zone_service = zone_service
        self.livreur_service = livreur_service

    # ---------- création et consultation ----------
    def creer(self, client_id: int, data: ColisCreate) -> ColisDetailResponse:
        self.client_service.consulter(client_id)
        self.destinataire_service.consulter(data.id_destinataire)
        self.zone_service.consulter(data.id_zone)

        try:
            colis = self.repo.add(to_entity(client_id, data))
            self.repo.flush()
            colis.numero_suivi = generer_numero_suivi(colis.id)
            self.repo.add_historique(
                HistoriqueLivraison(
                    id_colis=colis.id, statut=Statut.CREE, commentaire="Colis créé"
                )
            )
            self.repo.commit()
        except Exception:
            self.repo.rollback()
            raise
        return to_detail(colis)

    def consulter(self, colis_id: int) -> ColisDetailResponse:
        return to_detail(self._get_ou_404(colis_id))

    def suivre(self, numero_suivi: str) -> SuiviResponse:
        colis = self.repo.get_by_numero_suivi(numero_suivi)
        if colis is None:
            raise ColisIntrouvable(numero_suivi)
        return to_suivi(colis)

    # ---------- affectation ----------
    def affecter(self, colis_id: int, livreur_id: int) -> ColisDetailResponse:
        colis = self._get_ou_404(colis_id)
        if colis.statut not in STATUTS_AFFECTABLES:
            raise AffectationInterdite(colis.statut)

        livreur = self.livreur_service.consulter(livreur_id)  # 404 si inconnu
        if livreur.id_zone != colis.id_zone:
            raise LivreurHorsZone()
        if colis.id_livreur == livreur_id:
            raise ColisDejaAffecte(livreur_id)

        ancien = colis.id_livreur
        colis.id_livreur = livreur_id
        nom = f"{livreur.prenom} {livreur.nom}"
        if ancien is None:
            commentaire = f"Affecté au livreur {livreur_id} ({nom}) au statut {colis.statut.value}"
        else:
            commentaire = (
                f"Réaffecté du livreur {ancien} au livreur {livreur_id} ({nom}) "
                f"au statut {colis.statut.value}"
            )
        self._enregistrer(colis, commentaire)
        return to_detail(colis)

    def annuler_affectation(self, colis_id: int) -> ColisDetailResponse:
        colis = self._get_ou_404(colis_id)
        if colis.statut not in STATUTS_AFFECTABLES:
            raise AffectationInterdite(colis.statut)
        if colis.id_livreur is None:
            raise AucuneAffectation()

        ancien = colis.id_livreur
        colis.id_livreur = None
        self._enregistrer(
            colis, f"Affectation du livreur {ancien} annulée au statut {colis.statut.value}"
        )
        return to_detail(colis)

    # ---------- cycle de vie ----------
    def changer_statut(
        self, livreur_id: int, colis_id: int, cible: Statut, commentaire: str | None
    ) -> ColisDetailResponse:
        self.livreur_service.consulter(livreur_id)  # 404 si inconnu
        colis = self._get_ou_404(colis_id)

        if colis.id_livreur != livreur_id:
            raise LivreurNonAssigne()

        suivant = statut_suivant(colis.statut)
        if cible != suivant:
            raise TransitionInvalide(colis.statut, cible, suivant)

        if cible == Statut.LIVRE and not colis.chemin_preuve_livraison:
            raise PreuveManquante()

        colis.statut = cible
        self._enregistrer(colis, commentaire)
        return to_detail(colis)




        # ---------- suppression ----------
    def supprimer(self, colis_id: int) -> None:
        colis = self._get_ou_404(colis_id)
        if colis.statut != Statut.CREE:
            raise SuppressionInterdite(colis.statut)
        try:
            self.repo.delete(colis)  # l'historique est supprimé avec lui (cascade)
            self.repo.commit()
        except Exception:
            self.repo.rollback()
            raise



    # ---------- preuve de livraison ----------
    def deposer_preuve(
        self, livreur_id: int, colis_id: int, contenu: bytes
    ) -> ColisDetailResponse:
        self.livreur_service.consulter(livreur_id)
        colis = self._get_ou_404(colis_id)

        if colis.id_livreur != livreur_id:
            raise LivreurNonAssigne()
        if colis.statut != Statut.EN_TRANSIT:
            raise PreuveHorsTransit()

        if not contenu:
            raise FichierInvalide("Le fichier est vide")
        if len(contenu) > MAX_PREUVE_OCTETS:
            raise FichierInvalide("Fichier trop volumineux (5 Mo maximum)")
        extension = detecter_extension(contenu)
        if extension is None:
            raise FichierInvalide("Format non accepté : JPEG, PNG ou PDF uniquement")

        ancien = colis.chemin_preuve_livraison
        nouveau = enregistrer_fichier(colis.id, extension, contenu)
        colis.chemin_preuve_livraison = nouveau
        try:
            self.repo.commit()
        except Exception:
            self.repo.rollback()
            supprimer_fichier(nouveau)  # on ne laisse pas de fichier orphelin
            raise
        if ancien:
            supprimer_fichier(ancien)  # un nouveau dépôt remplace l'ancien
        return to_detail(colis)


        # ---------- modification ----------
    def modifier(self, colis_id: int, data: ColisUpdate) -> ColisDetailResponse:
        colis = self._get_ou_404(colis_id)
        champs = data.model_dump(exclude_unset=True, exclude_none=True)

        if colis.statut == Statut.LIVRE:
            raise ColisLivreNonModifiable()
        if (set(champs) - {"priorite"}) and colis.statut != Statut.CREE:
            raise ModificationInterdite(colis.statut)

        if "id_destinataire" in champs:
            self.destinataire_service.consulter(champs["id_destinataire"])
        zone_changee = "id_zone" in champs and champs["id_zone"] != colis.id_zone
        if zone_changee:
            self.zone_service.consulter(champs["id_zone"])

        for champ, valeur in champs.items():
            setattr(colis, champ, valeur)

        if zone_changee and colis.id_livreur is not None:
            ancien = colis.id_livreur
            colis.id_livreur = None
            self._enregistrer(
                colis,
                f"Affectation du livreur {ancien} annulée : zone du colis modifiée "
                f"(statut {colis.statut.value})",
            )
        else:
            try:
                self.repo.commit()
            except Exception:
                self.repo.rollback()
                raise
        return to_detail(colis)

    # ---------- listes ----------
    def lister(
        self, filtres: FiltresColis, tri: str, ordre: str, params: PageParams
    ) -> Page[ColisResponse]:
        colis, total = self.repo.search(filtres, tri, ordre, params.offset, params.size)
        return build_page([to_response(c) for c in colis], total, params)

    def lister_du_client(
        self, client_id: int, filtres: FiltresColis, tri: str, ordre: str, params: PageParams
    ) -> Page[ColisResponse]:
        self.client_service.consulter(client_id)  # 404 si inconnu
        filtres.client_id = client_id
        return self.lister(filtres, tri, ordre, params)

    def lister_du_livreur(
        self, livreur_id: int, filtres: FiltresColis, tri: str, ordre: str, params: PageParams
    ) -> Page[ColisResponse]:
        self.livreur_service.consulter(livreur_id)  # 404 si inconnu
        filtres.livreur_id = livreur_id
        return self.lister(filtres, tri, ordre, params)

    def historique(self, colis_id: int) -> list[HistoriqueResponse]:
        colis = self._get_ou_404(colis_id)
        return [HistoriqueResponse.model_validate(ligne) for ligne in colis.historique]

    
    def _get_ou_404(self, colis_id: int) -> Colis:
        colis = self.repo.get_by_id(colis_id)
        if colis is None:
            raise ColisIntrouvable(colis_id)
        return colis

    def _enregistrer(self, colis: Colis, commentaire: str | None) -> None:
        """Ajoute la ligne d'historique et valide : modification + historique, ensemble."""
        try:
            self.repo.add_historique(
                HistoriqueLivraison(
                    id_colis=colis.id, statut=colis.statut, commentaire=commentaire
                )
            )
            self.repo.commit()
        except Exception:
            self.repo.rollback()
            raise
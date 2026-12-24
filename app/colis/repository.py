from sqlalchemy import func, or_, select
from sqlalchemy.orm import Session

from app.colis.models import Colis, HistoriqueLivraison, Statut
from app.colis.schemas import FiltresColis

TRIS = {
    "date_creation": Colis.date_creation,
    "priorite": Colis.priorite,
    "statut": Colis.statut,
    "ville": Colis.ville_destination,
    "poids": Colis.poids,
}


class ColisRepository:
    def __init__(self, db: Session):
        self.db = db

    def add(self, colis: Colis) -> Colis:
        self.db.add(colis)
        return colis

    def add_historique(self, ligne: HistoriqueLivraison) -> None:
        self.db.add(ligne)

    def get_by_id(self, colis_id: int) -> Colis | None:
        return self.db.get(Colis, colis_id)

    def get_by_numero_suivi(self, numero_suivi: str) -> Colis | None:
        return self.db.scalar(select(Colis).where(Colis.numero_suivi == numero_suivi))

    def delete(self, colis: Colis) -> None:
        self.db.delete(colis)

    def search(self, f: FiltresColis, tri: str, ordre: str, offset: int, limit: int):
        stmt = select(Colis)
        if f.statut:
            stmt = stmt.where(Colis.statut == f.statut)
        if f.zone_id is not None:
            stmt = stmt.where(Colis.id_zone == f.zone_id)
        if f.ville:
            stmt = stmt.where(func.lower(Colis.ville_destination) == f.ville.lower())
        if f.priorite:
            stmt = stmt.where(Colis.priorite == f.priorite)
        if f.livreur_id is not None:
            stmt = stmt.where(Colis.id_livreur == f.livreur_id)
        if f.client_id is not None:
            stmt = stmt.where(Colis.id_client_expediteur == f.client_id)
        if f.en_cours is True:
            stmt = stmt.where(Colis.statut != Statut.LIVRE)
        if f.en_cours is False:
            stmt = stmt.where(Colis.statut == Statut.LIVRE)
        if f.q:
            motif = f"%{f.q}%"
            stmt = stmt.where(
                or_(
                    Colis.numero_suivi.ilike(motif),
                    Colis.description.ilike(motif),
                    Colis.ville_destination.ilike(motif),
                )
            )

        total = self.db.scalar(select(func.count()).select_from(stmt.subquery()))
        colonne = TRIS[tri]
        sens = colonne.desc() if ordre == "desc" else colonne.asc()
        items = self.db.scalars(
            stmt.order_by(sens, Colis.id.desc()).offset(offset).limit(limit)
        ).all()
        return list(items), total



    def flush(self) -> None:
        self.db.flush()

    def commit(self) -> None:
        self.db.commit()

    def rollback(self) -> None:
        self.db.rollback()
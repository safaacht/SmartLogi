from app.core.exceptions import (
    ConflictError,
    ForbiddenError,
    NotFoundError,
    UnprocessableError,
)


class ColisIntrouvable(NotFoundError):
    def __init__(self, identifiant: int | str):
        super().__init__(f"Colis {identifiant} introuvable")


class LivreurNonAssigne(ForbiddenError):
    def __init__(self):
        super().__init__("Ce livreur n'est pas assigné à ce colis")


class TransitionInvalide(ConflictError):
    def __init__(self, actuel, cible, suivant):
        if suivant is None:
            message = f"Le colis est déjà {actuel.value} : plus aucun changement de statut possible"
        else:
            message = (
                f"Transition {actuel.value} -> {cible.value} interdite : "
                f"le prochain statut est {suivant.value}"
            )
        super().__init__(message)


class PreuveManquante(UnprocessableError):
    def __init__(self):
        super().__init__("Une preuve de livraison est obligatoire pour passer au statut LIVRE")


class LivreurHorsZone(UnprocessableError):
    def __init__(self):
        super().__init__("Ce livreur n'appartient pas à la zone du colis")


class AffectationInterdite(ConflictError):
    def __init__(self, statut):
        super().__init__(
            f"Affectation impossible au statut {statut.value} "
            "(autorisée seulement à CREE, COLLECTE et EN_STOCK)"
        )


class ColisDejaAffecte(ConflictError):
    def __init__(self, livreur_id: int):
        super().__init__(f"Ce colis est déjà affecté au livreur {livreur_id}")


class AucuneAffectation(ConflictError):
    def __init__(self):
        super().__init__("Ce colis n'a aucun livreur affecté")



class SuppressionInterdite(ConflictError):
    def __init__(self, statut):
        super().__init__(
            f"Suppression impossible au statut {statut.value} : "
            "seul un colis au statut CREE peut être supprimé"
        )


class PreuveHorsTransit(ConflictError):
    def __init__(self):
        super().__init__("La preuve ne peut être déposée qu'au statut EN_TRANSIT")


class FichierInvalide(UnprocessableError):
    def __init__(self, raison: str):
        super().__init__(raison)        

class ColisLivreNonModifiable(ConflictError):
    def __init__(self):
        super().__init__("Un colis LIVRE n'est plus modifiable")


class ModificationInterdite(ConflictError):
    def __init__(self, statut):
        super().__init__(
            f"Au statut {statut.value}, seule la priorité est modifiable "
            "(les autres champs ne le sont qu'au statut CREE)"
        )        
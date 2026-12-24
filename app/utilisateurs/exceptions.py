from app.core.exceptions import ConflictError, NotFoundError


class UtilisateurIntrouvable(NotFoundError):
    def __init__(self, utilisateur_id: int):
        super().__init__(f"Compte {utilisateur_id} introuvable")


class EmailDejaUtilise(ConflictError):
    def __init__(self):
        super().__init__("Cet email est déjà utilisé par un autre compte")


class FicheDejaLiee(ConflictError):
    def __init__(self):
        super().__init__("Cette fiche a déjà un compte")


class SuppressionDeSoiInterdite(ConflictError):
    def __init__(self):
        super().__init__("Vous ne pouvez pas supprimer votre propre compte")


class LivreurAvecColisEnCours(ConflictError):
    def __init__(self):
        super().__init__("Ce livreur a des colis non livrés : réaffectez-les d'abord")

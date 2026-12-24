from app.core.exceptions import ConflictError, NotFoundError


class LivreurIntrouvable(NotFoundError):
    def __init__(self, livreur_id: int):
        super().__init__(f"Livreur {livreur_id} introuvable")


class LivreurNonSupprimable(ConflictError):
    def __init__(self):
        super().__init__("Ce livreur ne peut pas être supprimé : il a des colis")


class ZoneLivreurNonModifiable(ConflictError):
    def __init__(self):
        super().__init__(
            "La zone de ce livreur ne peut pas être modifiée : il a des colis non livrés"
        )

class LivreurLieACompte(ConflictError):
    def __init__(self):
        super().__init__("Ce livreur est lié à un compte : supprimez d'abord le compte")        
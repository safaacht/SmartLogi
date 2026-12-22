from app.core.exceptions import ConflictError, NotFoundError


class DestinataireIntrouvable(NotFoundError):
    def __init__(self, destinataire_id: int):
        super().__init__(f"Destinataire {destinataire_id} introuvable")


class DestinataireNonSupprimable(ConflictError):
    def __init__(self):
        super().__init__("Ce destinataire ne peut pas être supprimé : il a des colis")
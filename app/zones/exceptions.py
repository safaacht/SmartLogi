from app.core.exceptions import ConflictError , NotFoundError


class ZoneIntrouvable(NotFoundError) :
    def __init__(self, zone_id = int):
        super().__init__(f"Zone {zone_id} introuvable")


class CodePostalDejaUtilise(ConflictError):
    def __init__(self):
        super().__init__("Ce code postal est déjà utilisé par une autre zone")


class ZoneNonSupprimable(ConflictError):
    def __init__(self):
        super().__init__("Cette zone ne peut pas être supprimée : elle est encore utilisée")
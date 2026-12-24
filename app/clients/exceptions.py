from app.core.exceptions import ConflictError, NotFoundError


class ClientIntrouvable(NotFoundError):
    def __init__(self, client_id: int):
        super().__init__(f"Client {client_id} introuvable")


class EmailClientDejaUtilise(ConflictError):
    def __init__(self):
        super().__init__("Cet email est déjà utilisé par un autre client")


class ClientNonSupprimable(ConflictError):
    def __init__(self):
        super().__init__("Ce client ne peut pas être supprimé : il a des colis")

class ClientLieACompte(ConflictError):
    def __init__(self):
        super().__init__("Ce client est lié à un compte : supprimez d'abord le compte")

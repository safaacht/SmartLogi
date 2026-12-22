from app.clients.models import ClientExpediteur
from app.clients.schemas import ClientCreate, ClientResponse


def to_entity(data: ClientCreate) -> ClientExpediteur:
    return ClientExpediteur(**data.model_dump())


def to_response(client: ClientExpediteur) -> ClientResponse:
    return ClientResponse.model_validate(client)
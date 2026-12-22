from app.zones.models import Zone
from app.zones.schemas import ZoneCreate , ZoneResponse


def to_entity(data: ZoneCreate) -> Zone :
    return Zone(nom = data.nom, code_postal = data.code_postal)

def to_response(zone : Zone) -> ZoneResponse :
    return ZoneResponse.model_validate(zone)
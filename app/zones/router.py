from fastapi import APIRouter, Depends, Query, status

from app.core.pagination import Page, PageParams
from app.zones.dependencies import get_zone_service
from app.zones.schemas import ZoneCreate, ZoneResponse, ZoneUpdate
from app.zones.service import ZoneService

router = APIRouter(prefix = "/zones" , tags = ["zones"])

@router.post("",response_model = ZoneResponse, status_code = status.HTTP_201_CREATED)
def creer_zone(data:ZoneCreate,service : ZoneService = Depends(get_zone_service)):
    return service.creer(data)

@router.get("",response_model = Page[ZoneResponse])
def lister_zone(
    q: str | None = Query(None, description="Recherche par nom ou code postal"),
    params: PageParams = Depends(),
    service: ZoneService = Depends(get_zone_service),
    ):
    return service.lister(q,params)


@router.get("/{zone_id}" , response_model = ZoneResponse)
def consulter_zone(zone_id : int , service : ZoneService = Depends(get_zone_service)):
    return service.consulter(zone_id)


@router.put("/{zone_id}", response_model=ZoneResponse)
def modifier_zone(
    zone_id: int, data: ZoneUpdate, service: ZoneService = Depends(get_zone_service)
    ):
    return service.modifier(zone_id, data)


@router.delete("/{zone_id}", status_code=status.HTTP_204_NO_CONTENT)
def supprimer_zone(zone_id: int, service: ZoneService = Depends(get_zone_service)):
    service.supprimer(zone_id)
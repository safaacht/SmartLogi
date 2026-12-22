from sqlalchemy import func, or_, select
from sqlalchemy.orm import Session

from app.zones.models import Zone

class ZoneRepository:
    def __init__(self, db: Session):
        self.db = db


    def add(self , zone:Zone) -> Zone :
        self.db.add(zone)
        return zone

    def get_by_id(self,zone_id:int) -> Zone | None :
        return self.db.get(Zone,zone_id)

    def get_by_code_postal(self,code_postal:str) -> Zone | None :
        return self.db.scalar(select(Zone).where(Zone.code_postal == code_postal))


    def search(self, q: str | None, offset: int, limit: int) -> tuple[list[Zone], int]:
        stmt = select(Zone)
        if q:
            motif = f"%{q}%"
            stmt = stmt.where(or_(Zone.nom.ilike(motif), Zone.code_postal.ilike(motif)))
        total = self.db.scalar(select(func.count()).select_from(stmt.subquery()))
        items = self.db.scalars(
            stmt.order_by(Zone.nom, Zone.id).offset(offset).limit(limit)
        ).all()
        return list(items), total

    

    def delete(self, zone: Zone) -> None:
        self.db.delete(zone)

    def commit(self) -> None:
        self.db.commit()

    def rollback(self) -> None:
        self.db.rollback()
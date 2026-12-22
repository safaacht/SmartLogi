from sqlalchemy import func, or_, select
from sqlalchemy.orm import Session

from app.destinataires.models import Destinataire


class DestinataireRepository:
    def __init__(self, db: Session):
        self.db = db

    def add(self, destinataire: Destinataire) -> Destinataire:
        self.db.add(destinataire)
        return destinataire

    def get_by_id(self, destinataire_id: int) -> Destinataire | None:
        return self.db.get(Destinataire, destinataire_id)

    def search(self, q: str | None, offset: int, limit: int):
        stmt = select(Destinataire)
        if q:
            motif = f"%{q}%"
            stmt = stmt.where(
                or_(
                    Destinataire.nom.ilike(motif),
                    Destinataire.prenom.ilike(motif),
                    Destinataire.email.ilike(motif),
                )
            )
        total = self.db.scalar(select(func.count()).select_from(stmt.subquery()))
        items = self.db.scalars(
            stmt.order_by(Destinataire.nom, Destinataire.id).offset(offset).limit(limit)
        ).all()
        return list(items), total

    def delete(self, destinataire: Destinataire) -> None:
        self.db.delete(destinataire)

    def commit(self) -> None:
        self.db.commit()

    def rollback(self) -> None:
        self.db.rollback()
from sqlalchemy import func, or_, select
from sqlalchemy.orm import Session

from app.clients.models import ClientExpediteur


class ClientRepository:
    def __init__(self, db: Session):
        self.db = db

    def add(self, client: ClientExpediteur) -> ClientExpediteur:
        self.db.add(client)
        return client

    def get_by_id(self, client_id: int) -> ClientExpediteur | None:
        return self.db.get(ClientExpediteur, client_id)

    def get_by_email(self, email: str) -> ClientExpediteur | None:
        return self.db.scalar(
            select(ClientExpediteur).where(ClientExpediteur.email == email)
        )

    def search(self, q: str | None, offset: int, limit: int):
        stmt = select(ClientExpediteur)
        if q:
            motif = f"%{q}%"
            stmt = stmt.where(
                or_(
                    ClientExpediteur.nom.ilike(motif),
                    ClientExpediteur.prenom.ilike(motif),
                    ClientExpediteur.email.ilike(motif),
                )
            )
        total = self.db.scalar(select(func.count()).select_from(stmt.subquery()))
        items = self.db.scalars(
            stmt.order_by(ClientExpediteur.nom, ClientExpediteur.id)
            .offset(offset)
            .limit(limit)
        ).all()
        return list(items), total

    def delete(self, client: ClientExpediteur) -> None:
        self.db.delete(client)

    def commit(self) -> None:
        self.db.commit()

    def rollback(self) -> None:
        self.db.rollback()
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.utilisateurs.models import RoleUtilisateur, Utilisateur


class UtilisateurRepository:
    def __init__(self, db: Session):
        self.db = db

    def add(self, utilisateur: Utilisateur) -> Utilisateur:
        self.db.add(utilisateur)
        return utilisateur

    def get_by_id(self, utilisateur_id: int) -> Utilisateur | None:
        return self.db.get(Utilisateur, utilisateur_id)

    def get_by_email(self, email: str) -> Utilisateur | None:
        return self.db.scalar(select(Utilisateur).where(Utilisateur.email == email.lower()))

    def get_by_fiche(
        self, id_livreur: int | None, id_client_expediteur: int | None
    ) -> Utilisateur | None:
        if id_livreur is not None:
            condition = Utilisateur.id_livreur == id_livreur
        else:
            condition = Utilisateur.id_client_expediteur == id_client_expediteur
        return self.db.scalar(select(Utilisateur).where(condition))

    def search(self, role: RoleUtilisateur | None, offset: int, limit: int):
        stmt = select(Utilisateur)
        if role:
            stmt = stmt.where(Utilisateur.role == role)
        total = self.db.scalar(select(func.count()).select_from(stmt.subquery()))
        items = self.db.scalars(
            stmt.order_by(Utilisateur.id).offset(offset).limit(limit)
        ).all()
        return list(items), total

    def delete(self, utilisateur: Utilisateur) -> None:
        self.db.delete(utilisateur)

    def commit(self) -> None:
        self.db.commit()

    def rollback(self) -> None:
        self.db.rollback()

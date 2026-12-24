from sqlalchemy import func, or_, select
from sqlalchemy.orm import Session

from app.livreurs.models import Livreur
from app.colis.models import Colis, Statut

class LivreurRepository:
    def __init__(self, db: Session):
        self.db = db

    def add(self, livreur: Livreur) -> Livreur:
        self.db.add(livreur)
        return livreur

    def get_by_id(self, livreur_id: int) -> Livreur | None:
        return self.db.get(Livreur, livreur_id)

    def search(self, q: str | None, zone_id: int | None, offset: int, limit: int):
        stmt = select(Livreur)
        if q:
            motif = f"%{q}%"
            stmt = stmt.where(
                or_(
                    Livreur.nom.ilike(motif),
                    Livreur.prenom.ilike(motif),
                    Livreur.telephone.ilike(motif),
                )
            )
        if zone_id is not None:
            stmt = stmt.where(Livreur.id_zone == zone_id)
        total = self.db.scalar(select(func.count()).select_from(stmt.subquery()))
        items = self.db.scalars(
            stmt.order_by(Livreur.nom, Livreur.id).offset(offset).limit(limit)
        ).all()
        return list(items), total

    def delete(self, livreur: Livreur) -> None:
        self.db.delete(livreur)

    def commit(self) -> None:
        self.db.commit()

    def rollback(self) -> None:
        self.db.rollback()

    def compter_colis_non_livres(self, livreur_id: int) -> int:
        return self.db.scalar(
            select(func.count())
            .select_from(Colis)
            .where(Colis.id_livreur == livreur_id, Colis.statut != Statut.LIVRE)
        )
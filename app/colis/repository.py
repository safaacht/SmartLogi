from sqlalchemy import select
from sqlalchemy.orm import Session

from app.colis.models import Colis, HistoriqueLivraison


class ColisRepository:
    def __init__(self, db: Session):
        self.db = db

    def add(self, colis: Colis) -> Colis:
        self.db.add(colis)
        return colis

    def add_historique(self, ligne: HistoriqueLivraison) -> None:
        self.db.add(ligne)

    def get_by_id(self, colis_id: int) -> Colis | None:
        return self.db.get(Colis, colis_id)

    def get_by_numero_suivi(self, numero_suivi: str) -> Colis | None:
        return self.db.scalar(select(Colis).where(Colis.numero_suivi == numero_suivi))

    def delete(self, colis: Colis) -> None:
        self.db.delete(colis)

    def flush(self) -> None:
        self.db.flush()

    def commit(self) -> None:
        self.db.commit()

    def rollback(self) -> None:
        self.db.rollback()
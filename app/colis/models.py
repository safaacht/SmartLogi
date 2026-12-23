import enum
from datetime import datetime
from decimal import Decimal

from sqlalchemy import DateTime, Enum, ForeignKey, Numeric, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class Statut(str,enum.Enum) :
    CREE = "CREE"
    COLLECTE = "COLLECTE"
    EN_STOCK = "EN_STOCK"
    EN_TRANSIT = "EN_TRANSIT"
    LIVRE = "LIVRE"



class Priorite(str, enum.Enum):
    BASSE = "BASSE"
    NORMALE = "NORMALE"
    HAUTE = "HAUTE"




class Colis(Base):
    __tablename__ = "colis"

    id: Mapped[int] = mapped_column(primary_key=True)
    numero_suivi: Mapped[str] = mapped_column(String(40),unique=True)
    description: Mapped[str] = mapped_column(String(500))
    poids: Mapped[Decimal] = mapped_column(Numeric(10, 2))
    statut: Mapped[Statut] = mapped_column(Enum(Statut, name="statut_colis"))
    priorite: Mapped[Priorite] = mapped_column(Enum(Priorite, name="priorite_colis"))
    ville_destination: Mapped[str] = mapped_column(String(100), index=True)
    date_creation: Mapped[datetime] = mapped_column(DateTime(timezone=True),server_default=func.now())
    chemin_preuve_livraison: Mapped[str | None] = mapped_column(String(255))
    id_client_expediteur: Mapped[int] = mapped_column(ForeignKey("clients_expediteurs.id"),index=True)
    id_destinataire: Mapped[int] = mapped_column(ForeignKey("destinataires.id"), index=True)
    id_zone: Mapped[int] = mapped_column(ForeignKey("zones.id"), index=True)
    id_livreur: Mapped[int | None] = mapped_column(ForeignKey("livreurs.id"), index=True)


    #suppression d'un colis automatiquement supprime son historique 'on delete cascade)
    historique: Mapped[list["HistoriqueLivraison"]] = relationship(
        back_populates = "colis",
        cascade = "all, delete-orphan",
        order_by = "HistoriqueLivraison.id"
    )



class HistoriqueLivraison(Base):
    __tablename__ = "historique_livraison"

    id: Mapped[int] = mapped_column(primary_key=True)
    id_colis: Mapped[int] = mapped_column(ForeignKey("colis.id"), index=True)
    statut: Mapped[Statut] = mapped_column(Enum(Statut, name="statut_historique"))
    date_changement: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )
    commentaire: Mapped[str | None] = mapped_column(String(500))

    colis : Mapped["Colis"] = relationship(back_populates="historique")
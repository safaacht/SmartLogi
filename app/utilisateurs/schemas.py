from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field, field_validator, model_validator

from app.utilisateurs.models import RoleUtilisateur


class UtilisateurCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    email: EmailStr = Field(examples=["livreur1@smartlogi.ma"])
    mot_de_passe: str = Field(min_length=8)
    role: RoleUtilisateur
    id_livreur: int | None = Field(default=None, gt=0)
    id_client_expediteur: int | None = Field(default=None, gt=0)

    @field_validator("mot_de_passe")
    @classmethod
    def limite_bcrypt(cls, valeur: str) -> str:
        if len(valeur.encode()) > 72:
            raise ValueError("72 octets au maximum")
        return valeur

    @model_validator(mode="after")
    def role_et_fiche_coherents(self):
        attendu = {
            RoleUtilisateur.GESTIONNAIRE: (False, False),
            RoleUtilisateur.LIVREUR: (True, False),
            RoleUtilisateur.CLIENT: (False, True),
        }[self.role]
        fourni = (self.id_livreur is not None, self.id_client_expediteur is not None)
        if fourni != attendu:
            raise ValueError(
                "LIVREUR exige id_livreur seul, CLIENT exige id_client_expediteur seul, "
                "GESTIONNAIRE n'a aucune fiche"
            )
        return self


class UtilisateurResponse(BaseModel):
    """Ne contient jamais le mot de passe ni son hash."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    email: str
    role: RoleUtilisateur
    date_creation: datetime
    id_livreur: int | None
    id_client_expediteur: int | None


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"

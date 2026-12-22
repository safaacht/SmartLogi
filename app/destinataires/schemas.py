from pydantic import BaseModel, ConfigDict, EmailStr, Field


class DestinataireBase(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    nom: str = Field(min_length=1, max_length=100)
    prenom: str = Field(min_length=1, max_length=100)
    email: EmailStr
    telephone: str = Field(pattern=r"^\+?\d{9,15}$")
    adresse: str = Field(min_length=1, max_length=255)


class DestinataireCreate(DestinataireBase):
    pass


class DestinataireUpdate(DestinataireBase):
    pass


class DestinataireResponse(DestinataireBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
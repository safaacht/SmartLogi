from pydantic import BaseModel, ConfigDict, EmailStr, Field


class ClientBase(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    nom: str = Field(min_length=1, max_length=100, examples=["Alaoui"])
    prenom: str = Field(min_length=1, max_length=100, examples=["Sara"])
    email: EmailStr = Field(examples=["sara.alaoui@gmail.com"])
    telephone: str = Field(pattern=r"^\+?\d{9,15}$", examples=["0612345678"])
    adresse: str = Field(min_length=1, max_length=255, examples=["12 rue Hassan II, Tanger"])


class ClientCreate(ClientBase):
    pass


class ClientUpdate(ClientBase):
    pass


class ClientResponse(ClientBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
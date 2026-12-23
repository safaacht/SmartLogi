from pydantic import BaseModel, ConfigDict, Field


class LivreurBase(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    nom: str = Field(min_length=1, max_length=100, examples=["Bennani"])
    prenom: str = Field(min_length=1, max_length=100, examples=["Youssef"])
    telephone: str = Field(pattern=r"^\+?\d{9,15}$", examples=["0661234567"])
    vehicule: str = Field(min_length=1, max_length=100, examples=["Camionnette"])
    id_zone: int = Field(gt=0, examples=[1])


class LivreurCreate(LivreurBase):
    pass


class LivreurUpdate(LivreurBase):
    pass


class LivreurResponse(LivreurBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
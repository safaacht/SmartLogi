from pydantic import BaseModel , ConfigDict , Field

class ZoneBase(BaseModel):
    model_config = ConfigDict(str_strip_whitespace = True)

    nom : str = Field(min_length=1, max_length=100, examples=["Tanger Centre"])
    code_postal : str = Field(pattern=r"^\d{5}$", examples=["90000"])


class ZoneCreate(ZoneBase):
    pass


class ZoneUpdate(ZoneBase):
    pass


class ZoneResponse(ZoneBase):
    model_config = ConfigDict(from_attributes = True)

    id: int
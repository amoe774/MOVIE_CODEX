#creaing movies pydantic schemas
from pydantic import ConfigDict,BaseModel
from typing import Optional

class MovieCreate(BaseModel):
    title: str
    description: str
    release_year: int
    image: Optional[str] = None
    is_downloadable: bool = False

class MovieUpdate(BaseModel):
    title: str | None =None
    description: str |None = None
    relese_year: int | None = None
    image: str | None = None
    is_downloadable: bool | None = None
    

class MovieResponse(BaseModel):
    id: int
    title: str
    description: str
    release_year: int
    image: Optional[str] = None
    is_downloadable: bool


    model_config = ConfigDict(
        from_attributes=True
    )



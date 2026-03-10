from pydantic import BaseModel
from typing import Optional

class SerieSchema(BaseModel):
    id: str
    title: Optional[str] = None
    ano_lancamento: int

class Config: 
    from_attributes = True
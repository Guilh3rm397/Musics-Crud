from pydantic import BaseModel

class Music(BaseModel):
    titulo: str
    artista: str
    album: str
    ano: int
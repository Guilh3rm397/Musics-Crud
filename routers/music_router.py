from fastapi import APIRouter
from schemas.music_schema import Music
from services.music_service import *

router = APIRouter()

@router.get("/musics")
def list_musics():
    return get_all_musics_service()


@router.post("/musics")
def create_music(music: Music):
    return create_music_service(music)
    

@router.get("/musics/{music_id}")
def get_music(music_id: str):
    return get_music_by_id_service(music_id)


@router.put("/musics/{music_id}")
def update_music(music_id: str, music: Music):
    return update_music_service(music_id, music)


@router.delete("/musics/{music_id}")
def delete_music(music_id: str):
    return delete_music_service(music_id)
from repositories.music_repository import *
from bson import ObjectId

def format_music(music):
    music["_id"] = str(music["_id"])
    return music

def create_music_service(music):
    result = create_music(music.model_dump())
    return {"message": "Music created", "id": str(result.inserted_id)}

def get_all_musics_service():
    musics = get_all_musics()
    return [format_music(music) for music in musics]

def get_music_by_id_service(music_id):
    try:
        music = get_music_by_id(music_id)
    except:
        return {"error": "Invalid ID"}
    if not music:
        return {"error": "Music not found"}
    return format_music(music)

def update_music_service(music_id, music):
    try:
        result = update_music(music_id, music.model_dump())
    except:
        return {"error": "Invalid ID"}
    if result.matched_count == 0:
        return {"error": "Music not found"}
    return {"message": "Music Updated"}

def delete_music_service(music_id):
    try:
        result = delete_music(music_id)
    except:
        return {"error": "Invalid ID"}
    if result.deleted_count == 0:
        return {"error": "Music not found"}
    return {"message": "Music deleted"}
from database import music_collection
from bson import ObjectId

def create_music(music_dict):
    return music_collection.insert_one(music_dict)

def get_all_musics():
    return list(music_collection.find())

def get_music_by_id(music_id):
    return music_collection.find_one({"_id": ObjectId(music_id)})

def update_music(music_id, music_dict):
    return music_collection.update_one(
        {"_id": ObjectId(music_id)},
        {"$set": music_dict}
    )

def delete_music(music_id):
    return music_collection.delete_one(
        {"_id": ObjectId(music_id)}
    )
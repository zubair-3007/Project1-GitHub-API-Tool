import json

SAVE_FILE="data/raw.json"
with open(SAVE_FILE, "r") as f:
    data = json.load(f)

def most_starred(data):
    if data["repos"]:
        star = 0
        for i in data["repos"]:
            if i["stars"] >= star:
                star = i["stars"]
                starred = i
        return starred["name"]
    return None

def most_used_language(data):
    if data["repos"]:
        language = {}
        for i in data["repos"]:
            if i["language"] is not None:
                if i["language"] in language:
                    language[i["language"]]  = language[i["language"]] +1
                else:
                    language[i["language"]] = 1
        most_language = None
        count =0
        for key,value in language.items():
            if value > count:
                most_language = key
                count = value
        return most_language
    return None


def latest_update(data):
    if data["repos"]:
        latest = ""
        latest_repo = None
        for i in data["repos"]:
            if i["last_updated"]>latest:
                latest = i["last_updated"]
                latest_repo = i["name"]
        return latest_repo
    return None


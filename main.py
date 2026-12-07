from fetch import fetch_username,get_repos
from questions import most_used_language,latest_update,most_starred
import json 
import requests
import logging
import os

SAVE_FILE = "data/raw.json"
user_name = "zubair-3007"

def save_data(data):
    os.makedirs("data", exist_ok=True)
    with open(SAVE_FILE, "w") as f:
        json.dump(data, f, indent=4)

def load_data():
    try:
        with open(SAVE_FILE,"r") as f:
            return json.load(f)
    except (FileNotFoundError,json.JSONDecodeError):
        return None

def main():
    try:
        data = {"user" : fetch_username(user_name),
                "repos" : get_repos(user_name)}
        save_data(data)
        print(data)
    except requests.RequestException as e:
        load  = load_data()
        if load is not None:
            logging.warning(f"{e}, API failed, using previously saved data")
            print(load)
        else:
            logging.error(f"{e} there's no saved data to fall back on.")
            raise SystemExit(1)

    load = load_data()
    most_starred_repo = most_starred(load)
    most_used_language_repo = most_used_language(load)
    latest_updated_repo = latest_update(load)

   
    print( f"------------------------------------------------------------------\n"
          f" Which is the user's most-starred repo? | {most_starred_repo}    \n"
          f" Which language does the user use most? | {most_used_language_repo}        \n"
          f" Which repo was updated most recently?  | {latest_updated_repo}    \n"
          f"------------------------------------------------------------------"
    )





if __name__ == "__main__":
    main()
    

    


from fetch import fetch_username,get_repos
from questions import most_used_language,latest_update,most_starred
import json 
import requests
import logging
import os
import argparse
from dotenv import load_dotenv

SAVE_FILE = "data/raw.json"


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

def parsing():
    parser = argparse.ArgumentParser()
    parser.add_argument("username",help="Github username")
    parser.add_argument("-v","--verbose", action="store_true",help="Enable verbose output")
    args = parser.parse_args()
    if args.verbose:
        logging.basicConfig(level=logging.DEBUG)
    else:
        logging.basicConfig(level=logging.WARNING) 

    logging.basicConfig(
        level=logging.DEBUG if args.verbose else logging.WARNING,
        format="%(levelname)s: %(message)s",
        force=True
    )   
    return args

def answers(a,b,c):
    print(  f"------------------------------------------------------------------\n"
            f" Which is the user's most-starred repo? | {a}    \n"
            f" Which language does the user use most? | {b}        \n"
            f" Which repo was updated most recently?  | {c}    \n"
            f"------------------------------------------------------------------")

def main():
    load_dotenv()
    token = os.getenv("GIT_TOKEN")


    args = parsing()

    try:
        data = {"user" : fetch_username(args.username,token),
                "repos" : get_repos(args.username,token)}
        save_data(data)
        logging.debug(data)
    except requests.RequestException as e:
        data = load_data()
        if data is not None:
            if data["user"]["login"].lower() == args.username.lower():
                logging.warning(f"{e}, API failed, using previously saved data")
                logging.debug(data)
            else:
                logging.error("the API failed and the saved data belongs to a different user")
                raise SystemExit(1)
        else:
            logging.error(f"{e} there's no saved data to fall back on.")
            raise SystemExit(1)

    most_starred_repo = most_starred(data)
    most_used_language_repo = most_used_language(data)
    latest_updated_repo = latest_update(data)

    answers(most_starred_repo,most_used_language_repo,latest_updated_repo)


if __name__ == "__main__":
    main()
    

    


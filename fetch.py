import requests
import logging

logging.basicConfig(level=logging.INFO)
BASE = "https://api.github.com"
TIMEOUT = 5

def fetch_username(name):
    """This function will fetch the given github username using github APi"""
    logging.info(f"Fetching data for the username:{name}" )
    reply = requests.get(f"{BASE}/users/{name}",timeout=TIMEOUT)
    logging.info(f"Response status code: {reply.status_code}")
    reply.raise_for_status()
    data = reply.json()

    return {
        "login" : data["login"],
        "name" : data["name"],
        "public_repos" : data["public_repos"],
        "followers" : data["followers"]
    }

def get_repos(name):
    #per page 100 will only show 100 pages if a repo exceed 100 it will not show the remaining ones
    params = {"per_page" : 100}

    logging.info("Fetching the user repos!")
    reply= requests.get(f"{BASE}/users/{name}/repos", params=params, timeout=TIMEOUT)
    logging.info(f"Response status code: {reply.status_code}")
    reply.raise_for_status()
    
    data = reply.json()

    summary = [{"name" : repo["name"], "stars" : repo['stargazers_count'],    "last_updated" : repo["updated_at"],    "language" : repo["language"]} for repo in data]

    return summary

if __name__ == "__main__":
    repos = get_repos("torvalds")
    print(len(repos))
    print(repos[:2])
                 
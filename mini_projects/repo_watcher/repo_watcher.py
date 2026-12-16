import os
import requests
from dotenv import load_dotenv
from pydantic import BaseModel
import json
import logging

SNAPSHOT_FILE = "mini_projects/repo_watcher/repos_snapshot.json"
LOG_FILE = "mini_projects/repo_watcher/watcher.log"

class Repo(BaseModel):
    name: str
    stargazers_count: int

logging.basicConfig(
    filename=LOG_FILE,
    filemode="a",
    format="%(asctime)s - %(levelname)s - %(message)s",
    level=logging.INFO,
    force=True,
    encoding="utf-8"
)
logger = logging.getLogger(__name__)

def get_repos():
 
    load_dotenv()
    username = os.getenv("GITHUB_USERNAME")
    token = os.getenv("GITHUB_TOKEN")

    if username is None:
        print("Not found Username in .env")
    if token is None:
        print("Not found token in .env")
    if username is None or token is None:
        return []
    
    url = f"https://api.github.com/users/{username}/repos"
    headers = {'Authorization' :f"Bearer {token}"}
    params = {"per_page":100}

    try:
        response = requests.get(url, headers=headers, params=params, timeout=10)
        response.raise_for_status()
    except requests.RequestException as e:
        print(f"Error, {e}")
        logger.error(f"error, {e}")
        return []
    else:
        return response.json()
        
def save_snapshot(repo_list):
    repo_data = [r.model_dump() for r in repo_list]
    with open(SNAPSHOT_FILE, "w", encoding="utf-8")as f:
        json.dump(repo_data, f, indent=2)

def load_snapshot():
    if not os.path.exists(SNAPSHOT_FILE):
        return[]
    else:
        with open(SNAPSHOT_FILE, "r", encoding="utf-8")as f:
            return json.load(f)    


def compare(old, repo_list):
    old_stars = {item['name']: item['stargazers_count'] for item in old}
    for r in repo_list:
        if r.name not in old_stars:
            print(f"New repo {r.name}")
            logger.info(f"New repo {r.name}")
        elif r.stargazers_count != old_stars[r.name]:
            print(f"⭐ {r.name}: {old_stars[r.name]} -> {r.stargazers_count}")
            logger.info(f"⭐ {r.name}: {old_stars[r.name]} -> {r.stargazers_count}")
    

if __name__ == "__main__":
    old = load_snapshot()
    print("Old:", old)

    repos = get_repos()
    print("Total Repo:", len( repos))
    

    repo_list = []
    for repo in repos:
        r = Repo(**repo)
        repo_list.append(r)
        print(r.name, "-", r.stargazers_count, "⭐")

    compare(old, repo_list)

    if not repo_list:
        print("Nothing fetched , snapshot not saved")
        logger.warning("Nothing fetched")
    else:
        save_snapshot(repo_list)
        print("Snapshot saved  ✅")
        logger.info("Snapshot saved")



        

        




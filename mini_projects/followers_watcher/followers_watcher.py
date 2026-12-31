
from dotenv import load_dotenv
import os
import requests
import json
import logging


SNAPSHOT_FILE = "mini_projects/followers_watcher/followers_snapshot.json"
LOG_FILE = "mini_projects/followers_watcher/followers.log"

logging.basicConfig(
    filename=LOG_FILE,
    filemode="a",
    format="%(asctime)s - %(levelname)s - %(message)s",
    level=logging.INFO,
    force=True,
    encoding="utf-8"
)
logger = logging.getLogger(__name__)


load_dotenv()

def load_snapshot():
     if not os.path.exists(SNAPSHOT_FILE):
          return[]
     else:
          with open(SNAPSHOT_FILE, "r", encoding="utf-8")as f:
             try:
                return json.load(f)
             except json.JSONDecodeError:
               return []

def get_followers(username):
   token = os.getenv("GITHUB_TOKEN")
   if username is None:
        print("Username Not found in .env")
        return []
   elif token is None:
        print("token Not found in .env")
        return []
   
   url = f"https://api.github.com/users/{username}/followers"
   headers = {'Authorization' :f"Bearer {token}"}
   params = {"per_page":5}

   try:
        response = requests.get(url, headers=headers, params=params, timeout=10)
        response.raise_for_status()
   except requests.RequestException as e:
        print(f"Error {e}")
        logger.error(f"Error {e}")
        return[]
   else:
       get_data = [item["login"] for item in response.json()]
       return get_data

def compare_snapshot(old,new):
    new_follower,old_follower = [name for name in new if name not in old],[name for name in old if name not in new]
    return old_follower,new_follower

def save_snapshot(names):
     with open(SNAPSHOT_FILE , "w", encoding="utf-8") as f:
          json.dump(names, f, indent=2)

if __name__=="__main__":
     old = load_snapshot()
     print("old",old)
     new_followers = get_followers("octocat")
     print("followers:",new_followers)    

     if not new_followers:
          print("Nothing fetched, Snapshot not saved")
          logger.warning("Nothing fetched, Snapshot not saved")
    
     else:
          un,new= compare_snapshot(old,new_followers)
          
          for r in un:
             print("Unfollow:",r)
             logger.info(f"Unfollow {r}")

          for r in new:
            print("New follower:",r)
            logger.info(f"New follower {r}")
          
          save_snapshot(new_followers)
          print("Snapshot saved  ✅")
          logger.info("Snapshot saved  ✅")

   



    



# GitHub Followers Watcher

This script compares a GitHub user's old and new follower lists and shows who is new and who unfollowed.

It fetches all followers, page by page (100 per page), and keeps the old snapshot if the API call fails.

## Setup

Run these from the repo root:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install requests python-dotenv pytest
```

Create a `.env` file in the repo root:

```
GITHUB_TOKEN=your_token_here
```

## Run

```powershell
python mini_projects/followers_watcher/followers_watcher.py
```

Example output:

```
old ['andrew', 'willnorris', 'pfefferle', 'nertzy', 'noommi']
page 1: 5 followers
followers: ['andrew', 'willnorris', 'pfefferle', 'nertzy', 'nuomi']
Unfollow: noommi
New follower: nuomi
Snapshot saved  ✅
```

## Tests

```powershell
pytest mini_projects/followers_watcher -v
```
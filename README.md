# GitHub API Tool

A Python tool that fetches a GitHub user's profile and public repos, saves them to a JSON file, and falls back to the saved copy if the API fails.

## Features
- Fetches user info and repos from the GitHub REST API
- Returns clean data (only the fields needed)
- Uses timeouts and error handling
- Saves data to `data/raw.json`
- If the API fails, loads the last saved file and prints a warning

## Setup
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

## Usage
```bash
python main.py
```
Change `user_name` in `main.py` to fetch a different user.

## Questions this data can answer
1. Which is the user's most-starred repo?
2. Which language does the user use most?
3. Which repo was updated most recently?

## Notes
- GitHub allows 60 unauthenticated requests per hour.
- Only the first 100 repos are fetched (`per_page=100`)
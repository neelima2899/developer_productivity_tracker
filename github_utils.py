import requests

BASE_URL = "https://api.github.com"

def get_repos(username):
    url = f"{BASE_URL}/users/{username}/repos"
    response = requests.get(url)

    if response.status_code == 200:
        return response.json()
    return []

def get_repo_commits(username, repo_name):
    url = f"{BASE_URL}/repos/{username}/{repo_name}/commits"
    response = requests.get(url)

    if response.status_code == 200:
        return response.json()
    return []
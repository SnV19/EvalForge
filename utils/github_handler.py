import os
import uuid
from git import Repo

TEMP_DIR = "temp_repos"

def clone_repo(repo_url):
    unique_id = str(uuid.uuid4())[:8]
    repo_name = repo_url.split("/")[-1]
    repo_folder = f"{repo_name}_{unique_id}"

    repo_path = os.path.join(TEMP_DIR, repo_folder)

    Repo.clone_from(repo_url, repo_path)

    return repo_path
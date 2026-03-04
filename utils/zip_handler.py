import zipfile
import os
import shutil

TEMP_DIR = "temp_repos"

def extract_zip(uploaded_file):
    extract_path = os.path.join(TEMP_DIR, "uploaded_repo")

    if os.path.exists(extract_path):
        shutil.rmtree(extract_path)

    os.makedirs(extract_path, exist_ok=True)

    with zipfile.ZipFile(uploaded_file, 'r') as zip_ref:
        zip_ref.extractall(extract_path)

    return extract_path
import os

def scan_repository(repo_path):
    total_files = 0
    total_lines = 0
    languages = {}

    for root, dirs, files in os.walk(repo_path):
        for file in files:
            total_files += 1
            file_path = os.path.join(root, file)

            try:
                with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
                    lines = f.readlines()
                    total_lines += len(lines)

                ext = file.split(".")[-1]
                languages[ext] = languages.get(ext, 0) + 1
            except:
                continue

    return {
        "total_files": total_files,
        "total_lines": total_lines,
        "languages": languages
    }
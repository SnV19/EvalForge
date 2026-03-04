import os
import re

def analyze_scalability(repo_path):
    large_files = 0
    hardcoded_secrets = 0
    env_usage = False
    folder_count = 0

    for root, dirs, files in os.walk(repo_path):
        folder_count += len(dirs)

        for file in files:
            if file.endswith(".py"):
                file_path = os.path.join(root, file)

                try:
                    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
                        content = f.read()

                        if len(content.splitlines()) > 400:
                            large_files += 1

                        if re.search(r'api_key\s*=\s*["\'].*["\']', content.lower()):
                            hardcoded_secrets += 1

                        if "os.getenv" in content:
                            env_usage = True

                except:
                    continue

    score = 100
    improvements = []

    if large_files > 0:
        score -= 20
        improvements.append("Break very large files into modular components.")

    if hardcoded_secrets > 0:
        score -= 30
        improvements.append("Move API keys and secrets to environment variables.")

    if not env_usage:
        score -= 20
        improvements.append("Use environment variables for configuration management.")

    if folder_count < 2:
        score -= 20
        improvements.append("Improve modularity by organizing into folders.")

    score = max(score, 0)

    return {
        "score": score,
        "reasoning": f"Large Files: {large_files}, Hardcoded Secrets: {hardcoded_secrets}",
        "improvements": improvements
    }
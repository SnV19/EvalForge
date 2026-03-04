import os

def analyze_documentation(repo_path):
    readme_path = None

    for file in os.listdir(repo_path):
        if file.lower().startswith("readme"):
            readme_path = os.path.join(repo_path, file)
            break

    if not readme_path:
        return {
            "score": 30,
            "reasoning": "No README file found.",
            "improvements": ["Add a detailed README.md file."]
        }

    with open(readme_path, "r", encoding="utf-8", errors="ignore") as f:
        content = f.read().lower()

    score = 0
    improvements = []

    # Section Checks
    if "install" in content or "setup" in content:
        score += 20
    else:
        improvements.append("Add installation/setup instructions.")

    if "usage" in content or "how to use" in content:
        score += 20
    else:
        improvements.append("Add usage instructions.")

    if "architecture" in content or "structure" in content:
        score += 20
    else:
        improvements.append("Explain project architecture.")

    if "tech stack" in content or "technologies" in content:
        score += 20
    else:
        improvements.append("Mention tech stack clearly.")

    length_score = min(20, len(content) / 100)
    score += length_score

    return {
        "score": round(score, 2),
        "reasoning": f"README length score: {round(length_score,2)}",
        "improvements": improvements
    }
import os
from radon.complexity import cc_visit

def analyze_code_quality(repo_path):
    total_complexity = 0
    total_functions = 0
    total_lines = 0
    comment_lines = 0
    large_files = 0
    test_files = 0

    for root, dirs, files in os.walk(repo_path):
        for file in files:
            if file.endswith(".py"):
                file_path = os.path.join(root, file)

                if "test" in file.lower():
                    test_files += 1

                try:
                    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
                        content = f.read()
                        lines = content.splitlines()
                        total_lines += len(lines)

                        comment_lines += sum(1 for line in lines if line.strip().startswith("#"))

                        if len(lines) > 300:
                            large_files += 1

                        complexity = cc_visit(content)
                        total_complexity += sum(func.complexity for func in complexity)
                        total_functions += len(complexity)

                except:
                    continue

    # --- Scoring Logic ---
    avg_complexity = (total_complexity / total_functions) if total_functions else 0
    comment_ratio = (comment_lines / total_lines) if total_lines else 0

    complexity_score = max(0, 100 - avg_complexity * 5)
    comment_score = min(100, comment_ratio * 500)
    structure_score = max(0, 100 - large_files * 10)
    test_score = 100 if test_files > 0 else 50

    final_score = (
        0.35 * complexity_score +
        0.25 * comment_score +
        0.20 * structure_score +
        0.20 * test_score
    )

    improvements = []

    if avg_complexity > 10:
        improvements.append("Reduce cyclomatic complexity by modularizing large functions.")

    if comment_ratio < 0.1:
        improvements.append("Increase inline documentation and comments.")

    if large_files > 0:
        improvements.append("Break large files into smaller modules.")

    if test_files == 0:
        improvements.append("Add unit tests to improve reliability.")

    return {
        "score": round(final_score, 2),
        "reasoning": f"Avg Complexity: {avg_complexity:.2f}, Comment Ratio: {comment_ratio:.2f}",
        "improvements": improvements
    }
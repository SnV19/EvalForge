from sentence_transformers import SentenceTransformer, util
import torch

model = SentenceTransformer("all-MiniLM-L6-v2")

COMMON_IDEAS = [
    "AI chatbot",
    "To-do list application",
    "Expense tracker app",
    "Weather forecasting app",
    "E-learning platform",
    "Hospital management system",
    "Portfolio website",
    "Blogging platform",
    "Food delivery app"
]

def analyze_innovation(problem_statement):
    if not problem_statement:
        return {
            "score": 50,
            "reasoning": "No problem statement provided.",
            "improvements": ["Provide a clear problem statement."]
        }

    idea_embedding = model.encode(problem_statement, convert_to_tensor=True)
    common_embeddings = model.encode(COMMON_IDEAS, convert_to_tensor=True)

    similarities = util.cos_sim(idea_embedding, common_embeddings)

    max_similarity = torch.max(similarities).item()

    innovation_score = (1 - max_similarity) * 100
    innovation_score = round(innovation_score, 2)

    improvements = []

    if max_similarity > 0.7:
        improvements.append("Idea is similar to common hackathon themes. Consider differentiation.")

    return {
        "score": innovation_score,
        "reasoning": f"Max similarity to common ideas: {round(max_similarity,2)}",
        "improvements": improvements
    }
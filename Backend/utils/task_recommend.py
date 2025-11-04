from sklearn.metrics.pairwise import cosine_similarity
from utils.skill_extract import extract_embedding

# Define some sample career roles and skill keywords
roles = {
    "UI/UX Designer": "design user interfaces, wireframes, user experience, creativity, figma, sketch",
    "Web Developer": "build websites, html, css, javascript, react, node, frontend backend",
    "Data Analyst": "analyze data, python, statistics, visualization, excel, powerbi, tableau",
    "AI Engineer": "machine learning, python, deep learning, artificial intelligence, nlp, pytorch",
    "Cybersecurity Analyst": "network security, penetration testing, system protection, ethical hacking"
}

# Precompute role embeddings (for fast prediction)
role_embeddings = {role: extract_embedding(desc) for role, desc in roles.items()}

def recommend_role(user_text: str):
    user_vector = extract_embedding(user_text)
    best_role, best_score = None, -1

    for role, emb in role_embeddings.items():
        sim = cosine_similarity([user_vector], [emb])[0][0]
        if sim > best_score:
            best_role, best_score = role, sim

    return best_role

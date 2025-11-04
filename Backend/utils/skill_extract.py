from sentence_transformers import SentenceTransformer

# Load lightweight local model
model = SentenceTransformer('all-MiniLM-L6-v2')

def extract_embedding(text: str):
    """Convert text to an embedding vector"""
    embedding = model.encode(text)
    return embedding.tolist()

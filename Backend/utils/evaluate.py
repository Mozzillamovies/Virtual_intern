
    
    
from transformers import pipeline

classifier = pipeline("zero-shot-classification", model="facebook/bart-large-mnli")

def evaluate_text(text, keywords):
    result = classifier(text, keywords)
    return int(max(result['scores']) * 100)
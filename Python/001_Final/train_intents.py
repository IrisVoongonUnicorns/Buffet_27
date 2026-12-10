import json
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline
import joblib

with open(".Buffet_27/Python/001_Final/intents.json") as file:
    data = json.load(file)["intents"]

x = [] # tag
y = [] # patterns

for intent in data:
    for pattern in intent["patterns"]:
        x.append(intent["tag"])
        y.append(pattern)

FILLER = ["The", "a", "an", "and", "or", "but", "if", "then", "else", "when", "where", "how", "what", "why", "who", 
        "which", "can", "could", "would", "should", "will", "shall", "may", "might", "must", "do", "does", "did", "have", 
        "has", "had", "be", "am", "is", "are", "was", "were", "to", "of", "in", "on", "for", "with", "at", "by", "from", 
        "as", "that", "this", "these", "those"]

model = Pipeline([
    ("vectorizer", CountVectorizer(stop_words=FILLER)),
    ("classifier", MultinomialNB(alpha=0.1))
])

model.fit(y, x)

joblib.dump(model, ".Buffet_27/Python/001_Final/intents.pkl")
print("Job is done.")
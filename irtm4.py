import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans

# Sample documents
docs = [
    "data mining",
    "data analysis", 
    "football match",
    "cricket football"
]

# Convert to TF-IDF vectors
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(docs)

# Apply K-Means (K=2)
kmeans = KMeans(n_clusters=2, random_state=42, n_init=10)
kmeans.fit(X)

# Results
print("Cluster labels:", kmeans.labels_)
print("\nDocuments in clusters:")
for i, (doc, label) in enumerate(zip(docs, kmeans.labels_)):
    print(f"Doc{i+1}: '{doc}' -> Cluster {label}")
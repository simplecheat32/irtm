from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Document collection
documents = [
    "information retrieval system",
    "text mining techniques", 
    "retrieval and mining systems"
]

# User query
query = "information retrieval"

# TF-IDF Vectorization
vectorizer = TfidfVectorizer()
all_docs = documents + [query]
tfidf_vectors = vectorizer.fit_transform(all_docs)

# Compute cosine similarity between query and each document
query_vector = tfidf_vectors[-1]
doc_vectors = tfidf_vectors[:-1]
similarity_scores = cosine_similarity(query_vector, doc_vectors).flatten()

# Rank documents
ranked = sorted([(i+1, score) for i, score in enumerate(similarity_scores)], 
                key=lambda x: x[1], reverse=True)

# Display results
print("Cosine Similarity Scores:")
for doc_id, score in enumerate(similarity_scores, 1):
    print(f"  Document {doc_id}: {score:.4f}")

print("\nRanked Documents (highest to lowest):")
for doc_id, score in ranked:
    print(f"  Rank {ranked.index((doc_id, score))+1}: Doc{doc_id} (Score: {score:.4f}) -> \"{documents[doc_id-1]}\"")
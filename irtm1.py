import math
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Input documents
doc1 = "Data is the oil of the digital economy"
doc2 = "Data is a new oil"

# Create document list
documents = [doc1, doc2]

# Create term frequency vectors using CountVectorizer
vectorizer = CountVectorizer()
tf_matrix = vectorizer.fit_transform(documents)

# Display vocabulary
print("\n Vocabulary:", vectorizer.get_feature_names_out())

# Display vectors as arrays
doc_vectors = tf_matrix.toarray()
print(f"\ndoc1_vector = {doc_vectors[0].tolist()}")
print(f"\ndoc2_vector = {doc_vectors[1].tolist()}")

# Compute cosine similarity
similarity = cosine_similarity(doc_vectors[0].reshape(1, -1), 
                              doc_vectors[1].reshape(1, -1))

print(f"\nCosine Similarity: {similarity[0][0]:.4f}")
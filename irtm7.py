import math

# Documents
docs = {
    "D1": "information retrieval system",
    "D2": "retrieval model and system",
    "D3": "information system design"
}

N = len(docs)

# Tokenize
def tokenize(text):
    return text.lower().split()

tokenized_docs = {doc_id: tokenize(text) for doc_id, text in docs.items()}

# Get all unique terms
vocabulary = set()
for tokens in tokenized_docs.values():
    vocabulary.update(tokens)
vocabulary = sorted(vocabulary)

# Calculate TF
print("=" * 60)
print("TERM FREQUENCY (TF)")
print("=" * 60)
print(f"{'Term':15}", end="")
for doc_id in tokenized_docs:
    print(f"{doc_id:8}", end="")
print()

tf_table = {}
for term in vocabulary:
    print(f"{term:15}", end="")
    for doc_id, tokens in tokenized_docs.items():
        tf = tokens.count(term)
        tf_table.setdefault(term, {})[doc_id] = tf
        print(f"{tf:8}", end="")
    print()

# Calculate DF
print("\n" + "=" * 60)
print("DOCUMENT FREQUENCY (DF)")
print("=" * 60)
df_table = {}
for term in vocabulary:
    df = sum(1 for tokens in tokenized_docs.values() if term in tokens)
    df_table[term] = df
    print(f"{term:15} -> {df}")

# Calculate IDF
print("\n" + "=" * 60)
print("INVERSE DOCUMENT FREQUENCY (IDF)")
print("=" * 60)
idf_table = {}
for term in vocabulary:
    df = df_table[term]
    idf = math.log(N / df)
    idf_table[term] = idf
    print(f"{term:15} -> log({N}/{df}) = {idf:.4f}")

# Summary table
print("\n" + "=" * 60)
print("SUMMARY (TF, DF, IDF)")
print("=" * 60)
print(f"{'Term':12} {'DF':6} {'IDF':8} ", end="")
for doc_id in tokenized_docs:
    print(f"TF-{doc_id:6}", end="")
print()
print("-" * 60)

for term in vocabulary:
    print(f"{term:12} {df_table[term]:<6} {idf_table[term]:<8.4f} ", end="")
    for doc_id in tokenized_docs:
        print(f"{tf_table[term][doc_id]:<8}", end="")
    print()
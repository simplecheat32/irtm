import re

def remove_stopwords_custom(text):
    stop_words = set([
        'a', 'an', 'the', 'and', 'or', 'but', 'if', 'because', 'as', 'what',
        'which', 'this', 'that', 'these', 'those', 'then', 'just', 'so', 'than',
        'such', 'both', 'through', 'about', 'for', 'is', 'am', 'are', 'was', 'were',
        'be', 'been', 'being', 'have', 'has', 'had', 'do', 'does', 'did', 'but',
        'at', 'by', 'with', 'from', 'here', 'there', 'when', 'where', 'how',
        'all', 'any', 'both', 'each', 'few', 'more', 'some', 'such', 'no', 'nor',
        'too', 'very', 'can', 'will', 'just', 'should', 'now', 'in', 'on', 'of', 'to'
    ])
    
    words = re.findall(r'\b\w+\b', text.lower())
    
    filtered_words = [word for word in words if word not in stop_words]
    
    return filtered_words

text = """Data science is one of the most important fields in the modern world.
It involves extracting knowledge and insights from structured and unstructured data.
Companies use data science to make better decisions and improve their products.
The process includes data collection, cleaning, analysis, and visualization.
Machine learning algorithms help in finding patterns and making predictions."""

print("\n \t ORIGINAL TEXT\n")
print(text)

original_words = re.findall(r'\b\w+\b', text.lower())
print(f"\nOriginal word count: {len(original_words)}")

filtered_words = remove_stopwords_custom(text)

print("\n \t TEXT AFTER STOP WORD REMOVAL\n")
print(' '.join(filtered_words))

print(f"\nFiltered word count: {len(filtered_words)}")
print(f"Stop words removed: {len(original_words) - len(filtered_words)}")


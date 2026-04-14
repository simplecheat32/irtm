import re
class SimpleStemmer:    
    def __init__(self):
        self.suffixes = [('ing$', ''), ('ed$', ''), ('ly$', ''), 
            ('es$', 'e'), ('ies$', 'y'), ('s$', '')]
    
    def stem(self, word):
        word = word.lower()
        for suffix, replacement in self.suffixes:
            if re.search(suffix, word):
                word = re.sub(suffix, replacement, word)
                break
        return word

def simple_stemming(text):
    stemmer = SimpleStemmer()
    words = re.findall(r'\b\w+\b', text.lower())
    stemmed = [stemmer.stem(word) for word in words]    
    return words, stemmed

text = """The cats were running quickly through the gardens.
They were happily playing with the colorful toys.
The children were jumping and laughing joyfully.
All the animals were eating their food peacefully.
The beautiful flowers were blooming beautifully in spring."""

original, stemmed = simple_stemming(text)

print("\n \t ORIGINAL TEXT: \n")
print(text)
print("\n \t AFTER STEMMING: \n")
print(' '.join(stemmed))
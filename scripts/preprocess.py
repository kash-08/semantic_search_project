import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

stop_words = set(stopwords.words("english"))

def preprocess_documents(documents):

    processed_docs = []

    for doc in documents:

        tokens = word_tokenize(doc["text"].lower())

        tokens = [w for w in tokens if w.isalnum() and w not in stop_words]

        clean_text = " ".join(tokens)

        processed_docs.append({
            "text": clean_text,
            "path": doc["path"],
            "name": doc["name"]
        })

    return processed_docs
import numpy as np
from sentence_transformers import SentenceTransformer

class SemanticSearch:

    def __init__(self, embeddings, documents):

        self.embeddings = embeddings
        self.documents = documents
        self.model = SentenceTransformer("all-MiniLM-L6-v2")

    def search(self, query, top_k=5):

        query_embedding = self.model.encode([query])

        similarities = np.dot(self.embeddings, query_embedding.T).flatten()

        top_indices = similarities.argsort()[-top_k:][::-1]

        results = []

        for i in top_indices:
            results.append(self.documents[i])

        return results
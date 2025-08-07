from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import re

class Retriever:
    def __init__(self, documents):
        # Split documents into paragraphs for finer retrieval granularity
        self.chunks = []
        for doc in documents:
            if doc:
                # Split into sentences for better granularity
                sentences = re.split(r'[.!?]+', doc)
                # Group sentences into chunks
                for i in range(0, len(sentences), 3):
                    chunk = ' '.join(sentences[i:i+3]).strip()
                    if chunk:  # Only add non-empty chunks
                        self.chunks.append(chunk)
        
        # Initialize TF-IDF
        self.vectorizer = TfidfVectorizer(
            ngram_range=(1, 2),  # Use both unigrams and bigrams
            stop_words='english'
        )
        if self.chunks:
            self.tfidf_matrix = self.vectorizer.fit_transform(self.chunks)
        else:
            self.tfidf_matrix = None

    def retrieve(self, query, top_k=3):
        if not self.chunks or self.tfidf_matrix is None:
            return ["No documents available"]
        
        # Transform query
        query_vec = self.vectorizer.transform([query])
        
        # Calculate similarity
        similarities = cosine_similarity(query_vec, self.tfidf_matrix).flatten()
        
        # Get top chunks
        top_indices = similarities.argsort()[-top_k:][::-1]
        return [self.chunks[i] for i in top_indices]
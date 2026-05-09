from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from store import load_data

def retrieve_similar(query):

    data = load_data()

    texts = [item["text"] for item in data]

    vectorizer = TfidfVectorizer()

    text_vectors = vectorizer.fit_transform(texts)

    query_vector = vectorizer.transform([query])

    similarities = cosine_similarity(
        query_vector,
        text_vectors
    )[0]

    best_index = similarities.argmax()

    best_match = data[best_index]

    return {
        "query": query,
        "top_match": best_match["text"],
        "similarity_score": float(similarities[best_index])
    }
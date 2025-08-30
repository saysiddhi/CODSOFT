from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Sample dataset
movies = {
    "Movie1": "Action Adventure",
    "Movie2": "Romantic Drama",
    "Movie3": "Action Thriller",
    "Movie4": "Comedy Drama",
    "Movie5": "Romantic Comedy"
}

# Convert to list for processing
titles = list(movies.keys())
descriptions = list(movies.values())

# Convert text data into vectors
vectorizer = CountVectorizer()
matrix = vectorizer.fit_transform(descriptions)

# Compute cosine similarity
similarity = cosine_similarity(matrix)

# Function to get recommendations
def recommend(movie_title):
    if movie_title not in titles:
        return "Movie not found!"
    
    idx = titles.index(movie_title)
    scores = list(enumerate(similarity[idx]))
    scores = sorted(scores, key=lambda x: x[1], reverse=True)
    
    print(f"Because you liked **{movie_title}**, you may also like:")
    for i, score in scores[1:3]:  # top 2 recommendations
        print(f"- {titles[i]} ({movies[titles[i]]})")

# Example usage
recommend("Movie1")

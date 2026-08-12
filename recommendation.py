import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# Load movie dataset
movies = pd.read_csv("movies.csv")


# Replace missing values
movies["genre"] = movies["genre"].fillna("")
movies["description"] = movies["description"].fillna("")


# Combine important movie information
movies["features"] = (
    movies["genre"] + " " +
    movies["description"]
)


# Convert text into numerical vectors
vectorizer = TfidfVectorizer(
    stop_words="english"
)

feature_matrix = vectorizer.fit_transform(
    movies["features"]
)


# Calculate similarity between movies
similarity_matrix = cosine_similarity(
    feature_matrix
)


def recommend_movies(movie_name, number_of_recommendations=5):

    # Convert input to lowercase
    movie_name = movie_name.lower()

    # Find matching movie
    matching_movies = movies[
        movies["title"].str.lower() == movie_name
    ]

    if matching_movies.empty:
        return None

    # Get movie index
    movie_index = matching_movies.index[0]

    # Get similarity scores
    similarity_scores = list(
        enumerate(
            similarity_matrix[movie_index]
        )
    )

    # Sort by similarity
    similarity_scores = sorted(
        similarity_scores,
        key=lambda x: x[1],
        reverse=True
    )

    # Remove the movie itself
    similarity_scores = similarity_scores[1:]

    # Select top recommendations
    recommended_movies = []

    for index, score in similarity_scores[
        :number_of_recommendations
    ]:

        recommended_movies.append({
            "title": movies.iloc[index]["title"],
            "genre": movies.iloc[index]["genre"],
            "similarity": round(score * 100, 2)
        })

    return recommended_movies
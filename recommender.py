import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class MovieRecommender:
    """Content-based movie recommender using TF-IDF and cosine similarity."""

    def __init__(self, csv_path="movies.csv"):
        self.movies = pd.read_csv(csv_path).fillna("")
        required = {"title", "genres", "overview", "keywords"}
        missing = required - set(self.movies.columns)
        if missing:
            raise ValueError(f"Dataset is missing columns: {', '.join(sorted(missing))}")

        # Give genres and keywords extra importance in the similarity calculation.
        self.movies["combined_features"] = (
            self.movies["genres"].astype(str).str.replace("|", " ", regex=False) + " " +
            self.movies["genres"].astype(str).str.replace("|", " ", regex=False) + " " +
            self.movies["overview"].astype(str) + " " +
            self.movies["keywords"].astype(str)
        )
        vectorizer = TfidfVectorizer(stop_words="english")
        feature_matrix = vectorizer.fit_transform(self.movies["combined_features"])
        self.similarity = cosine_similarity(feature_matrix, feature_matrix)

    def recommend(self, title, n=5):
        """Return up to n movies most similar to the supplied title."""
        matches = self.movies.index[self.movies["title"].str.casefold() == title.casefold()].tolist()
        if not matches:
            return self.movies.iloc[0:0].copy()

        movie_index = matches[0]
        scores = list(enumerate(self.similarity[movie_index]))
        scores = sorted(scores, key=lambda item: item[1], reverse=True)
        scores = [(idx, score) for idx, score in scores if idx != movie_index][:n]
        indices = [idx for idx, _ in scores]
        result = self.movies.iloc[indices].copy()
        result["similarity_score"] = [round(score, 3) for _, score in scores]
        return result

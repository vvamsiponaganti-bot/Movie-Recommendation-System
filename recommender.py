import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class MovieRecommender:

    def __init__(self, movie_file):
        self.movies = pd.read_csv(movie_file)
        self.movies['genres'] = self.movies['genres'].fillna('')

        vectorizer = CountVectorizer(token_pattern='[^|]+')
        genre_matrix = vectorizer.fit_transform(self.movies['genres'])
        self.cosine_sim = cosine_similarity(genre_matrix)

    def recommend(self, title, n=8):
        if title not in self.movies['title'].values:
            return []

        idx = self.movies[self.movies['title'] == title].index[0]
        sim_scores = list(enumerate(self.cosine_sim[idx]))
        sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)[1:n+1]

        movie_indices = [i[0] for i in sim_scores]
        return self.movies['title'].iloc[movie_indices].tolist()
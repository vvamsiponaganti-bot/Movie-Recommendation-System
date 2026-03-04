import pandas as pd

class PopularityRecommender:

    def __init__(self, ratings_file, movies_file):
        ratings = pd.read_csv(ratings_file)
        movies = pd.read_csv(movies_file)

        movie_stats = ratings.groupby('movieId').agg({
            'rating': ['mean', 'count']
        })

        movie_stats.columns = ['avg_rating', 'rating_count']
        movie_stats = movie_stats.reset_index()

        self.popular_movies = movie_stats.merge(movies, on='movieId')

    def recommend(self, n=10):
        return self.popular_movies.sort_values(
            by=['avg_rating', 'rating_count'],
            ascending=False
        ).head(n)[['title', 'avg_rating']]
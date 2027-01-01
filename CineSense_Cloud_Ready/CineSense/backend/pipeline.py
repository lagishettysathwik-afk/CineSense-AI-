from pathlib import Path
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

DATA = Path(__file__).resolve().parent.parent / 'data' / 'movies.csv'

class MoviePipeline:
    def __init__(self):
        self.movies = pd.read_csv(DATA).fillna('')
        self.movies['id'] = self.movies['id'].astype(int)
        self.movies['rating'] = self.movies['rating'].astype(float)
        self.movies['year'] = self.movies['year'].astype(int)
        # Repeat genres to give them more weight than plot keywords.
        text = self.movies.apply(lambda r: (' '.join(r.genres.split('|')) + ' ') * 3 + r.description + ' ' + r.director, axis=1)
        self.vectorizer = TfidfVectorizer(stop_words='english')
        self.features = self.vectorizer.fit_transform(text)
        self.similarity = cosine_similarity(self.features)

    def catalog(self, search='', genre=''):
        df = self.movies
        if search:
            df = df[df.title.str.contains(search, case=False, regex=False)]
        if genre:
            df = df[df.genres.apply(lambda x: genre.lower() in [g.lower() for g in x.split('|')])]
        return df.to_dict('records')

    def genres(self):
        return sorted({g for s in self.movies.genres for g in s.split('|')})

    def recommend(self, movie_id, limit=5):
        matches = self.movies.index[self.movies.id == movie_id]
        if len(matches) == 0:
            raise KeyError('Movie not found')
        i = matches[0]
        ranked = sorted((j for j in self.movies.index if j != i), key=lambda j: (-self.similarity[i,j], -self.movies.loc[j,'rating']))
        return [dict(self.movies.loc[j].to_dict(), similarity=round(float(self.similarity[i,j])*100, 1)) for j in ranked[:limit] if self.similarity[i,j] > 0]

    def stats(self):
        return {'movies': len(self.movies), 'genres': len(self.genres()), 'average_rating': round(float(self.movies.rating.mean()), 2), 'top_rated': self.movies.nlargest(5, 'rating').to_dict('records')}

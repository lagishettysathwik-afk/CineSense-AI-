from fastapi import APIRouter, HTTPException, Query
from .pipeline import MoviePipeline

router = APIRouter(prefix='/api')
pipeline = MoviePipeline()

@router.get('/health')
def health():
    return {'status': 'online', 'engine': 'TF-IDF + cosine similarity'}

@router.get('/movies')
def movies(search: str = '', genre: str = ''):
    return pipeline.catalog(search, genre)

@router.get('/genres')
def genres():
    return pipeline.genres()

@router.get('/stats')
def stats():
    return pipeline.stats()

@router.get('/recommend/{movie_id}')
def recommend(movie_id: int, limit: int = Query(5, ge=1, le=20)):
    try:
        return pipeline.recommend(movie_id, limit)
    except KeyError:
        raise HTTPException(status_code=404, detail='Movie not found')

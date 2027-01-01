# CineSense AI
A small content-based movie recommendation web app. Python/FastAPI backend, separate HTML/CSS/JavaScript frontend, scikit-learn TF-IDF and cosine similarity, single Dockerfile and main.py entry point.

## Run locally
Python 3.11 recommended.
```
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python main.py
```
Open http://localhost:8000 and http://localhost:8000/docs .

## Docker
```
docker build -t cinesense .
docker run --rm -p 8000:8000 cinesense
```

## Pipeline
CSV ingestion -> type normalization -> genre/plot/director text features -> TF-IDF vectorization -> cosine similarity -> ranked recommendations -> JSON API -> dashboard. Genre terms are repeated three times to emphasize genre. The vectorizer fits at startup; no external AI API or GPU is needed. This is a content-based ML recommender, not a collaborative-filtering or generative AI model. Similarity is a relative content score, not a probability. Ratings are illustrative static metadata, not live ratings. Catalog contains 32 manually curated movies; descriptions are short original summaries. Watchlist is stored in browser localStorage, not a shared database.

## Features
Search and genre filter, recommendations, similarity scores, watchlist, catalog statistics, responsive UI, Swagger docs. Select a movie and click Similar films.

## API
GET /api/health, /api/movies?search=&genre=, /api/genres, /api/stats, /api/recommend/{movie_id}?limit=5 (1–20).

## Limitations
Small static catalog, no user accounts or live movie metadata; recommendations rely on content rather than viewing history. Scores are cosine similarity times 100, not predicted ratings. Dataset is bundled in data/movies.csv.


## Public deployment on Render

1. Extract the ZIP and upload the contents of the CineSense folder to a GitHub repository. The Dockerfile must be at the repository root.
2. In Render, create a new Web Service and connect the repository. Select Docker as the runtime.
3. Deploy. Render provides a public HTTPS URL and sets PORT automatically.
4. Open the URL for the app, or append /docs for Swagger. Share the actual URL with your mentor.

The ZIP is source code, not a hosted service. A public URL exists only after deployment. Hosting may have usage limits or cold starts.

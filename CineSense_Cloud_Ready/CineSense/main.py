import os
from pathlib import Path
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
import uvicorn
from backend.api import router

ROOT = Path(__file__).resolve().parent
app = FastAPI(title='CineSense AI', version='1.0.0')
app.include_router(router)
app.mount('/static', StaticFiles(directory=ROOT / 'frontend'), name='static')

@app.get('/', include_in_schema=False)
def home():
    return FileResponse(ROOT / 'frontend' / 'index.html')

if __name__ == '__main__':
    uvicorn.run(app, host='0.0.0.0', port=int(os.environ.get('PORT', '8000')))

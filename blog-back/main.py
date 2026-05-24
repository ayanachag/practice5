from contextlib import asynccontextmanager

from fastapi import FastAPI
import uvicorn
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

from database import get_posts, init_db


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield


app = FastAPI(lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_methods=['*'],
    allow_headers=['*'],
)

app.mount('/static', StaticFiles(directory='dist'), name='static')


@app.get('/')
def get_index():
    return FileResponse('dist/index.html')


@app.get('/api/posts')
def get_posts_api():
    return get_posts()


if __name__ == '__main__':
    uvicorn.run('main:app', host='0.0.0.0', port=8088, reload=True)

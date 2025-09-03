from fastapi import FastAPI
from . import schema, models
from database import engine

app = FastAPI()

models.Base.metadata.create_all(bind=engine)


@app.post('/blogs')
def create(req: schema.Blog):
    return req




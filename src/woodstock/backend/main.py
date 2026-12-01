from fastapi import FastAPI

from woodstock.backend.services import RadarrRouter, DockerRouter

app = FastAPI()

app.include_router(RadarrRouter)
app.include_router(DockerRouter)

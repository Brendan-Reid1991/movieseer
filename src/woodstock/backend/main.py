from fastapi import FastAPI

from woodstock.backend.services import DockerRouter, RadarrRouter

app = FastAPI()

app.include_router(RadarrRouter)
app.include_router(DockerRouter)

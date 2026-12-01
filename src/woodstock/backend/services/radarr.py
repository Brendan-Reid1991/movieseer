from fastapi import APIRouter

from woodstock.service_apis.radarr import RadarrClient
from woodstock.service_apis.data_structures.radarr_models import Movie

router = APIRouter(prefix="/radarr", tags=["Radarr"])


@router.get("/recent_history")
async def fetch_radarr_recents(recents: int = 5):
    client = RadarrClient()
    history = await client.history()
    return history[:recents]


@router.get("/movie")
async def fetch_movie_details(movie_id: int) -> Movie:
    client = RadarrClient()
    return await client.movie(movie_id)


@router.get("/history_summary")
async def fetch_history_summary():
    client = RadarrClient()
    summary = await client.summarise_history()
    return summary

"""Radarr API v3 client."""

from __future__ import annotations

from collections import defaultdict
from typing import Literal, cast

from woodstock.config import RADARR_API_KEY, RADARR_URL

from .client_api import _ApiKeyClient, gateway
from .data_structures.radarr_models import (
    Movie,
    MovieHistoryEventType,
    RadarrHistoryEntry,
    RadarrQueueEntry,
)


@gateway("/radarr/api/v3")
class RadarrClient(_ApiKeyClient):
    """Radarr API v3 client.

    Constructs and owns its httpx.AsyncClient. Call ``aclose()`` to release connections on shutdown.

    Example
    -------
    radarr = RadarrClient()
    queue = await radarr.queue()
    film  = await radarr.movie(42)
    await radarr.aclose()
    """

    SERVICE_URL = RADARR_URL
    API_KEY = RADARR_API_KEY

    async def queue(self, page_length: int = 100) -> list[RadarrQueueEntry]:
        """Fetch the current download queue with embedded movie details."""
        data = cast(
            "dict[str, list[object]]",
            await self._get(
                "/queue",
                params={"pageSize": page_length, "includeMovie": True},
            ),
        )
        return [RadarrQueueEntry.model_validate(r) for r in data["records"]]

    async def history(
        self,
        page_length: int = 50,
        sort_by: str = "date",
        sort_order: Literal["asc", "desc"] = "desc",
    ) -> list[RadarrHistoryEntry]:
        """Fetch the global history log, sorted by date descending by default."""
        data = cast(
            "dict[str, list[object]]",
            await self._get(
                "/history",
                params={"pageSize": page_length, "sortKey": sort_by, "sortDir": sort_order},
            ),
        )
        return [RadarrHistoryEntry.model_validate(r) for r in data["records"]]

    @property
    async def library(self) -> dict[int, Movie]:
        """Get all movies in the library, indexed by their Radarr ID."""
        library = await self._get("/movie")
        return {entry["id"]: Movie.model_validate(entry) for entry in library}

    async def movie_details(self, movie_id: int) -> Movie:
        """Fetch full details for a single movie by its Radarr ID."""
        data = await self._get(f"/movie/{movie_id}")
        return Movie.model_validate(data)

    async def movie_history(self, movie_id: int) -> list[RadarrHistoryEntry]:
        """Fetch the event history for a specific movie."""
        data = cast(
            "list[object]", await self._get("/history/movie", params={"movieId": movie_id})
        )
        return [RadarrHistoryEntry.model_validate(r) for r in data]

    async def summarise_history(
        self,
        page_length: int = 50,
        sort_by: str = "date",
        sort_order: Literal["asc", "desc"] = "desc",
    ) -> tuple[tuple[Movie, list[MovieHistoryEventType]], ...]:
        raw_data = await self.history(
            page_length=page_length, sort_by=sort_by, sort_order=sort_order
        )
        events_per_id = summarise_events(raw_data)
        movies: tuple[Movie, ...] = tuple([await self.movie_details(_id) for _id in events_per_id])
        return tuple(zip(movies, events_per_id.values(), strict=True))


def summarise_events(history: list[RadarrHistoryEntry]) -> dict[int, list[MovieHistoryEventType]]:
    """Summarise the history by grouping events by movie_id."""
    by_movie_id = defaultdict(list)
    for entry in history[::-1]:
        by_movie_id[entry.movie_id].append(entry.event_type)
    return by_movie_id

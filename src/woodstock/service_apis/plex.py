from .client_api import _BaseClient
from woodstock.config import PLEX_URL, PLEX_API_KEY


class PlexClient(_BaseClient):
    SERVICE_URL = PLEX_URL

    def __init__(self, timeout: float = 10.0) -> None:
        super().__init__(
            url=self.SERVICE_URL,
            headers={"X-Plex-Token": PLEX_API_KEY, "Accept": "application/json"},
            timeout=timeout,
        )

    async def sync_library(self) ->None:
        await self._client.get("/library/sections/all/refresh")

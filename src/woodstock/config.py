import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parents[2] / ".env")

_MACHINE=os.getenv("MACHINE", "")
_TS=os.getenv("TAILSCALE_SUBNET", "")

HOST_IP=_MACHINE + "." + _TS

PLEX_PORT: int = int(os.getenv("PLEX_PORT", "32400"))
SEERR_PORT: int = int(os.getenv("SEERR_PORT", "5055"))
SONARR_PORT: int = int(os.getenv("SONARR_PORT", "8989"))
RADARR_PORT: int = int(os.getenv("RADARR_PORT", "7878"))
PROWLARR_PORT: int = int(os.getenv("PROWLARR_PORT", "9696"))
SABNZBD_PORT: int = int(os.getenv("SABNZBD_PORT", "8085"))


# ---------------------------------------------------------------------------
# Seerr
# ---------------------------------------------------------------------------

SEERR_URL: str = os.getenv("SEERR_URL", f"http://{HOST_IP}:{SEERR_PORT}")
SEERR_API_KEY: str = os.getenv("SEERR_API_KEY", "")

# ---------------------------------------------------------------------------
# Radarr
# ---------------------------------------------------------------------------

RADARR_URL: str = os.getenv("RADARR_URL", f"http://{HOST_IP}:{RADARR_PORT}")
RADARR_API_KEY: str = os.getenv("RADARR_API_KEY", "")

# ---------------------------------------------------------------------------
# Sonarr
# ---------------------------------------------------------------------------

SONARR_URL: str = os.getenv("SONARR_URL", f"http://{HOST_IP}:{SONARR_PORT}")
SONARR_API_KEY: str = os.getenv("SONARR_API_KEY", "")

# ---------------------------------------------------------------------------
# Prowlarr
# ---------------------------------------------------------------------------

PROWLARR_URL: str = os.getenv("PROWLARR_URL", f"http://{HOST_IP}:{PROWLARR_PORT}")
PROWLARR_API_KEY: str = os.getenv("PROWLARR_API_KEY", "")

# ---------------------------------------------------------------------------
# SABnzbd
# ---------------------------------------------------------------------------

SABNZBD_URL: str = os.getenv("SABNZBD_URL", f"http://{HOST_IP}:{SABNZBD_PORT}")
SABNZBD_API_KEY: str = os.getenv("SABNZBD_API_KEY", "")

# ---------------------------------------------------------------------------
# Plex
# ---------------------------------------------------------------------------

PLEX_URL: str = os.getenv("PLEX_URL", f"http://{HOST_IP}:{PLEX_PORT}")
PLEX_API_KEY: str = os.getenv("PLEX_API_KEY", "")


# ---------------------------------------------------------------------------

# ---------------------------------------------------------------------------


# ---------------------------------------------------------------------------
# Logging
# ---------------------------------------------------------------------------

LOG_FILE: str = os.getenv("LOG_FILE", "")
"""Absolute path for the log file. Empty string disables file logging."""

LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")

"""
Configuration module for Woodstock.

All environment variable reads are centralised here. No other module should
call `os.getenv` directly — import from this module instead. This ensures
that configuration is always found in one place and that env var names never
drift across files.
"""

import os
from dotenv import load_dotenv
from pathlib import Path

load_dotenv(Path(__file__).resolve().parents[2] / ".env")


HOST_IP: str = os.getenv("HOST_IP", "localhost")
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

SONARR_URL: str = os.getenv("SONARR_URL", f"http://{HOST_IP}:8989")
SONARR_API_KEY: str = os.getenv("SONARR_API_KEY", "")

# ---------------------------------------------------------------------------
# Prowlarr
# ---------------------------------------------------------------------------

PROWLARR_URL: str = os.getenv("PROWLARR_URL", f"http://{HOST_IP}:9696")
PROWLARR_API_KEY: str = os.getenv("PROWLARR_API_KEY", "")

# ---------------------------------------------------------------------------
# SABnzbd
# ---------------------------------------------------------------------------

SABNZBD_URL: str = os.getenv("SABNZBD_URL", f"http://{HOST_IP}:8085")
SABNZBD_API_KEY: str = os.getenv("SABNZBD_API_KEY", "")

# ---------------------------------------------------------------------------
# Plex
# ---------------------------------------------------------------------------

PLEX_URL: str = os.getenv("PLEX_URL", f"http://{HOST_IP}:32400")
PLEX_TOKEN: str = os.getenv("PLEX_TOKEN", "")


# ---------------------------------------------------------------------------
# External access (browser-facing URLs)
#
# HOST_IP is the Tailscale or local IP used to reach services from a browser.
# The port vars mirror the values in .env and are used by /api/config to build
# the links shown on the dashboard.
# ---------------------------------------------------------------------------


# ---------------------------------------------------------------------------
# Logging
# ---------------------------------------------------------------------------

LOG_FILE: str = os.getenv("LOG_FILE", "")
"""Absolute path for the log file. Empty string disables file logging."""

LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")

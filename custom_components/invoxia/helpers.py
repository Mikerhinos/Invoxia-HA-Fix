"""Helpers for Invoxia (unofficial) integration."""

from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING

from homeassistant.core import HomeAssistant
from homeassistant.helpers.aiohttp_client import async_create_clientsession

if TYPE_CHECKING:
    from gps_tracker import AsyncClient, Config


@dataclass
class GpsTrackerData:
    """Dynamic data associated to a GPS Tracker."""

    latitude: float
    longitude: float
    accuracy: int
    battery: int


def get_invoxia_client(hass: HomeAssistant, config: Config) -> AsyncClient:
    """Create an AsyncClient instance."""
    # Import at runtime to avoid import-time failures when package metadata is incomplete
    import os
    import sys
    # Add the vendored gps_tracker_lib directory to sys.path
    lib_path = os.path.join(os.path.dirname(__file__), "gps_tracker_lib")
    if lib_path not in sys.path:
        sys.path.insert(0, lib_path)
    from gps_tracker import AsyncClient  # pylint: disable=import-outside-toplevel

    auth = AsyncClient.get_auth(config)
    session = async_create_clientsession(hass, auth=auth)
    return AsyncClient(config=config, session=session)

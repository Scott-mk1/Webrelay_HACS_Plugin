import logging
from datetime import timedelta
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator
from .const import DEFAULT_SCAN_INTERVAL

_LOGGER = logging.getLogger(__name__)

class ControlByWebCoordinator(DataUpdateCoordinator):
    def __init__(self, hass, api):
        super().__init__(
            hass,
            logger=_LOGGER,
            name="ControlByWeb",
            update_interval=timedelta(seconds=DEFAULT_SCAN_INTERVAL)
        )
        self.api = api

    async def _async_update_data(self):
        return await self.api.fetch_state()
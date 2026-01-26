import asyncio
import xml.etree.ElementTree as ET
import logging
from datetime import timedelta

from homeassistant.helpers.update_coordinator import DataUpdateCoordinator, UpdateFailed

from .const import DEFAULT_PORT, UPDATE_INTERVAL

_LOGGER = logging.getLogger(__name__)


class ControlByWebCoordinator(DataUpdateCoordinator):
    def __init__(self, hass, entry):
        self.hass = hass
        self.entry = entry
        self.host = entry.data["host"]
        self.port = entry.data.get("port", DEFAULT_PORT)

        super().__init__(
            hass,
            _LOGGER,
            name=f"ControlByWeb {self.host}",
            update_interval=timedelta(seconds=UPDATE_INTERVAL),
        )

    async def _async_update_data(self):
        try:
            reader, writer = await asyncio.open_connection(self.host, self.port)

            request = (
                "GET /state.xml HTTP/1.0\r\n"
                f"Host: {self.host}\r\n"
                "\r\n"
            )

            writer.write(request.encode())
            await writer.drain()

            response = await reader.read()
            writer.close()
            await writer.wait_closed()

            raw = response.decode(errors="ignore")

            xml_start = raw.find("<?xml")
            if xml_start == -1:
                raise UpdateFailed("No XML found in response")

            xml_text = raw[xml_start:]
            root = ET.fromstring(xml_text)

            data = {}
            for child in root:
                data[child.tag] = int(child.text)

            return data

        except Exception as err:
            raise UpdateFailed(f"Communication error: {err}")

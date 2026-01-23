import aiohttp
from aiohttp import BasicAuth
import xml.etree.ElementTree as ET

class ControlByWebAPI:
    def __init__(self, host, username=None, password=None):
        self.base_url = f"http://{host}"
        self.auth = BasicAuth(username, password) if username else None

    async def fetch_state(self):
        async with aiohttp.ClientSession(auth=self.auth) as session:
            async with session.get(f"{self.base_url}/state.xml") as resp:
                resp.raise_for_status()
                text = await resp.text()

        return self._parse_xml(text)

    def _parse_xml(self, xml_text):
        root = ET.fromstring(xml_text)
        data = {}

        for child in root:
            data[child.tag] = child.text

        return data

    async def set_relay(self, relay, state):
        value = 1 if state else 0
        url = f"{self.base_url}/state.xml?relay{relay}={value}"

        async with aiohttp.ClientSession(auth=self.auth) as session:
            async with session.get(url) as resp:
                resp.raise_for_status()
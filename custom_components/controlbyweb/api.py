import aiohttp
from aiohttp import BasicAuth

class ControlByWebAPI:
    def __init__(self, host, username=None, password=None):
        self.base_url = f"http://{host}"
        self.auth = BasicAuth(username, password) if username else None

    async def fetch_state(self):
        async with aiohttp.ClientSession(auth=self.auth) as session:
            async with session.get(f"{self.base_url}/state.json") as resp:
                resp.raise_for_status()
                return await resp.json(content_type=None)

    async def set_relay(self, relay, state):
        value = 1 if state else 0
        url = f"{self.base_url}/state.json?relay{relay}={value}"

        async with aiohttp.ClientSession(auth=self.auth) as session:
            async with session.get(url) as resp:
                resp.raise_for_status()
import asyncio

from homeassistant.components.switch import SwitchEntity
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .const import DOMAIN


async def async_setup_entry(hass, entry, async_add_entities):
    coordinator = hass.data[DOMAIN][entry.entry_id]

    switches = []
    for key in coordinator.data:
        if key.startswith("relay") and key.endswith("state"):
            switches.append(ControlByWebRelaySwitch(coordinator, key))

    async_add_entities(switches)


class ControlByWebRelaySwitch(CoordinatorEntity, SwitchEntity):
    def __init__(self, coordinator, key):
        super().__init__(coordinator)
        self.key = key

        relay_num = key.replace("relay", "").replace("state", "")

        self._attr_name = f"Relay {relay_num}"
        self._attr_unique_id = f"{coordinator.host}_relay_{relay_num}"

    @property
    def is_on(self):
        return self.coordinator.data.get(self.key) == 1

    async def async_turn_on(self, **kwargs):
        await self._set_relay(1)

    async def async_turn_off(self, **kwargs):
        await self._set_relay(0)

    async def _set_relay(self, state):
        relay_num = self.key.replace("relay", "").replace("state", "")

        reader, writer = await asyncio.open_connection(self.coordinator.host, 80)

        request = (
            f"GET /state.xml?relay{relay_num}state={state} HTTP/1.0\r\n"
            f"Host: {self.coordinator.host}\r\n"
            "\r\n"
        )

        writer.write(request.encode())
        await writer.drain()
        await reader.read()

        writer.close()
        await writer.wait_closed()

        await self.coordinator.async_request_refresh()

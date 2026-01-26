from homeassistant.components.switch import SwitchEntity
from .const import DOMAIN

async def async_setup_entry(hass, entry, async_add_entities):
    coordinator = hass.data[DOMAIN][entry.entry_id]["coordinator"]

    switches = [
        ControlByWebRelay(coordinator, key)
        for key in coordinator.data
        if key.startswith("relay") and key.endswith("state")
    ]

    async_add_entities(switches)

class ControlByWebRelay(SwitchEntity):
    def __init__(self, coordinator, key):
        self.coordinator = coordinator
        self.key = key
        self._attr_name = f"ControlByWeb {key}"

    @property
    def is_on(self):
        return self.coordinator.data[self.key] == "1"

    async def async_turn_on(self, **kwargs):
        relay = self.key.replace("relay", "").replace("state", "")
        await self.coordinator.api.set_relay(relay, True)
        await self.coordinator.async_request_refresh()

    async def async_turn_off(self, **kwargs):
        relay = self.key.replace("relay", "").replace("state", "")
        await self.coordinator.api.set_relay(relay, False)
        await self.coordinator.async_request_refresh()
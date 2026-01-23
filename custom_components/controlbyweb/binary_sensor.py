from homeassistant.components.binary_sensor import BinarySensorEntity
from .const import DOMAIN

async def async_setup_entry(hass, entry, async_add_entities):
    coordinator = hass.data[DOMAIN][entry.entry_id]["coordinator"]

    sensors = [
        ControlByWebInput(coordinator, key)
        for key in coordinator.data
        if key.startswith("digitalInput")
    ]

    async_add_entities(sensors)

class ControlByWebInput(BinarySensorEntity):
    def __init__(self, coordinator, key):
        self.coordinator = coordinator
        self.key = key
        self._attr_name = f"ControlByWeb {key}"

    @property
    def is_on(self):
        return self.coordinator.data[self.key] == "1"
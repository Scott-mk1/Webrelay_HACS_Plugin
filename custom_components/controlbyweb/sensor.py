from homeassistant.components.sensor import SensorEntity
from .const import DOMAIN

async def async_setup_entry(hass, entry, async_add_entities):
    coordinator = hass.data[DOMAIN][entry.entry_id]["coordinator"]

    sensors = [
        ControlByWebSensor(coordinator, key)
        for key in coordinator.data
        if key.startswith(("analogInput", "register", "vin"))
    ]

    async_add_entities(sensors)

class ControlByWebSensor(SensorEntity):
    def __init__(self, coordinator, key):
        self.coordinator = coordinator
        self.key = key
        self._attr_name = f"ControlByWeb {key}"

    @property
    def native_value(self):
        return self.coordinator.data[self.key]
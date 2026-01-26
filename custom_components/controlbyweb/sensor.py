from homeassistant.components.sensor import SensorEntity
from .const import DOMAIN


async def async_setup_entry(hass, entry, async_add_entities):
    coordinator = hass.data[DOMAIN][entry.entry_id]

    sensors = []
    for key in coordinator.data:
        sensors.append(ControlByWebSensor(coordinator, key))

    async_add_entities(sensors)


class ControlByWebSensor(SensorEntity):
    def __init__(self, coordinator, key):
        self.coordinator = coordinator
        self.key = key
        self._attr_name = key
        self._attr_unique_id = f"{coordinator.host}_{key}_sensor"

    @property
    def native_value(self):
        return self.coordinator.data.get(self.key)

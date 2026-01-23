from .const import DOMAIN
from .api import ControlByWebAPI
from .coordinator import ControlByWebCoordinator

async def async_setup_entry(hass, entry):
    api = ControlByWebAPI(
        entry.data["host"],
        entry.data.get("username"),
        entry.data.get("password"),
    )

    coordinator = ControlByWebCoordinator(hass, api)
    await coordinator.async_config_entry_first_refresh()

    hass.data.setdefault(DOMAIN, {})[entry.entry_id] = {
        "api": api,
        "coordinator": coordinator
    }

    await hass.config_entries.async_forward_entry_setups(
        entry, ["switch", "binary_sensor", "sensor"]
    )

    return True
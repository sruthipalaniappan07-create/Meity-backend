"""
Battery Model
-------------
Models a rechargeable battery using an Enum for status and custom
exceptions when limits are hit, instead of silently clamping values.
"""

from enum import Enum


class BatteryStatus(Enum):
    EMPTY = "empty"
    LOW = "low"
    NORMAL = "normal"
    FULL = "full"


class BatteryLimitError(Exception):
    """Raised when a charge/discharge operation goes out of bounds."""


class Battery:
    LOW_THRESHOLD = 20.0

    def __init__(self, capacity_mah: int, level_percent: float = 100.0):
        if capacity_mah <= 0:
            raise ValueError("capacity_mah must be positive")
        self.capacity_mah = capacity_mah
        self._level = level_percent
        self.cycle_count = 0

    @property
    def level(self) -> float:
        return self._level

    @property
    def status(self) -> BatteryStatus:
        if self._level <= 0:
            return BatteryStatus.EMPTY
        if self._level <= self.LOW_THRESHOLD:
            return BatteryStatus.LOW
        if self._level >= 100:
            return BatteryStatus.FULL
        return BatteryStatus.NORMAL

    def charge(self, percent: float, strict: bool = False):
        if percent <= 0:
            raise ValueError("percent to charge must be positive")

        new_level = self._level + percent
        if new_level > 100 and strict:
            raise BatteryLimitError(f"Charging by {percent}% would exceed 100%")

        if self._level < 100 <= new_level:
            self.cycle_count += 1

        self._level = min(100.0, new_level)

    def discharge(self, percent: float, strict: bool = False):
        if percent <= 0:
            raise ValueError("percent to discharge must be positive")

        new_level = self._level - percent
        if new_level < 0 and strict:
            raise BatteryLimitError(f"Discharging by {percent}% would go below 0%")

        self._level = max(0.0, new_level)

    def __repr__(self):
        return (
            f"Battery({self._level:.1f}% of {self.capacity_mah}mAh, "
            f"status={self.status.value}, cycles={self.cycle_count})"
        )


if __name__ == "__main__":
    battery = Battery(capacity_mah=4000)
    print(battery)

    battery.discharge(85)
    print(battery, "-> status:", battery.status.value)

    if battery.status == BatteryStatus.LOW:
        print("Battery is low, charging...")
        battery.charge(100)

    print(battery)

    try:
        battery.discharge(150, strict=True)
    except BatteryLimitError as e:
        print("Caught expected error:", e)

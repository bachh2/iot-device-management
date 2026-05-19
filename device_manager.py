from typing import List, Dict


class DeviceManager:
    def __init__(self) -> None:
        self._devices: List[Dict] = []

    def add_device(self, device: Dict) -> None:
        self._devices.append(device)

    def get_devices(self) -> List[Dict]:
        return list(self._devices)

    def clear(self) -> None:
        self._devices.clear()

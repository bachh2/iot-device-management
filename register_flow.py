from typing import Callable


def register_device_flow(http_client, device_manager, base_url: str, payload: dict, result_callback: Callable = None) -> None:
    """Coordinate device registration: call HttpClient.register_device and on success add to device_manager.

    `result_callback` will be invoked as result_callback(success: bool, data: dict).
    """

    def on_response(success: bool, data: dict) -> None:
        if success:
            # assume server returns created device object
            device_manager.add_device(data)
        if result_callback:
            result_callback(success, data)

    http_client.register_device(base_url, payload, callback=on_response)

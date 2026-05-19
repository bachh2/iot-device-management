from datetime import datetime


DEFAULT_COMMANDS = [
    {
        "name": "Ping",
        "payload": {
            "action": "ping",
            "timestamp": "2026-03-27T12:00:00Z",
        },
    },
    {
        "name": "Login",
        "payload": {
            "action": "login",
            "username": "demo_user",
            "token": "replace-me",
        },
    },
    {
        "name": "Subscribe",
        "payload": {
            "action": "subscribe",
            "channel": "events",
        },
    },
    {
        "name": "Echo",
        "payload": {
            "action": "echo",
            "message": "hello from tkinter client",
        },
    },
    {
        "name": "HTTP POST sample",
        "payload": {
            "method": "POST",
            "path": "/api/commands",
            "headers": {
                "Content-Type": "application/json",
            },
            "body": {
                "action": "status",
            },
            "timeout": 10,
        },
    },
]


class AppLogger:
    def __init__(self, callback) -> None:
        self.callback = callback

    def log(self, message: str) -> None:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.callback(f"[{timestamp}] {message}\n")


def validate_device_input(device_id: str, device_type: str) -> (bool, str):
    """Basic client-side validation for device registration fields.

    Returns (is_valid, message)."""
    if not device_id or not str(device_id).strip():
        return False, "Device ID is required."
    if not device_type or not str(device_type).strip():
        return False, "Device type is required."
    # sensible length checks
    if len(device_id) > 128:
        return False, "Device ID is too long (max 128 chars)."
    if len(device_type) > 64:
        return False, "Device type is too long (max 64 chars)."
    return True, ""

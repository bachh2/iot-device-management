from utilities import validate_device_input


def test_validate_device_input_success():
    ok, msg = validate_device_input("dev-123", "sensor")
    assert ok is True
    assert msg == ""


def test_validate_device_input_missing_fields():
    ok, msg = validate_device_input("", "")
    assert ok is False
    assert "Device ID is required" in msg or "Device type is required" in msg

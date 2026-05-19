from register_flow import register_device_flow
from device_manager import DeviceManager


class DummyHttpClient:
    def __init__(self):
        self.called = False

    def register_device(self, base_url, payload, callback=None):
        self.called = True
        # simulate success with returned device object
        if callback:
            callback(True, payload)


def test_register_flow_adds_device_to_manager():
    http = DummyHttpClient()
    dm = DeviceManager()
    payload = {"device_id": "d99", "device_type": "sensor"}

    results = {}

    def result_cb(success, data):
        results['success'] = success
        results['data'] = data

    register_device_flow(http, dm, "http://example.com", payload, result_callback=result_cb)

    assert http.called is True
    assert results.get('success') is True
    assert len(dm.get_devices()) == 1
    assert dm.get_devices()[0]['device_id'] == 'd99'

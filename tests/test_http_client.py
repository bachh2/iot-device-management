import json
from unittest.mock import patch, Mock

from http_client import HttpClient


class DummyLogger:
    def log(self, msg: str) -> None:
        pass


def test_register_device_posts_to_correct_url():
    logger = DummyLogger()
    client = HttpClient(logger)

    base_url = "http://example.com/api"
    payload = {"device_id": "d1", "device_type": "t1"}

    mock_resp = Mock()
    mock_resp.status_code = 201
    mock_resp.reason = "Created"
    mock_resp.text = json.dumps({"device_id": "d1", "device_type": "t1"})
    mock_resp.json.return_value = {"device_id": "d1", "device_type": "t1"}

    with patch("http_client.requests.post", return_value=mock_resp) as mock_post:
        results = {}

        def cb(success, data):
            results['success'] = success
            results['data'] = data

        client.register_device(base_url, payload, callback=cb)

        # allow thread to start and run quickly
        import time
        time.sleep(0.1)

        mock_post.assert_called()
        called_url = mock_post.call_args[1]['url'] if 'url' in mock_post.call_args[1] else mock_post.call_args[0][0]
        assert called_url.endswith('/api/devices/register')
        assert results.get('success') is True
        assert isinstance(results.get('data'), dict)

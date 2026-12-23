from tests.test_products import temporal_path
from processing.clients import find_client

def test_client_found(temporal_path):
    client = find_client("compras@criaderosanfrancisco.example", temporal_path)
    assert client is not None

def test_client_not_found(temporal_path):
    client = find_client("doesnotexist@email.example", temporal_path)
    assert client is None
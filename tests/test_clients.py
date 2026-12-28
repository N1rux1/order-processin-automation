from tests.test_products import temporal_path
from processing.clients import find_client, check_credit

def test_client_found(temporal_path):
    client = find_client("compras@criaderosanfrancisco.example", temporal_path)
    assert client is not None

def test_client_not_found(temporal_path):
    client = find_client("doesnotexist@email.example", temporal_path)
    assert client is None

def test_client_is_none(temporal_path):
    credit_status = check_credit(809, 20, temporal_path)
    assert credit_status["status"] == False

def test_limit_exceeded(temporal_path):
    credit_status = check_credit(1, 1000000000, temporal_path)
    assert credit_status["status"] == False

def test_credit_aproved(temporal_path):
    credit_status = check_credit(1, 100, temporal_path)
    assert credit_status["status"] == True

def test_exact_credit(temporal_path):
    credit_status = check_credit(1, 9500, temporal_path)
    assert credit_status["status"] == True

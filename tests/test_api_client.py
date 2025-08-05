from services.api_client import get_top_cryptos, get_crypto_history

def test_get_top_cryptos():
    data = get_top_cryptos()
    assert isinstance(data, list)
    assert "name" in data[0]

def test_get_crypto_history():
    data = get_crypto_history("bitcoin")
    assert "prices" in data

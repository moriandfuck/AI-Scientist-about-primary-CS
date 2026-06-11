import pytest
from ai_scientist.services.mimo_client import MiMoClient

@pytest.mark.asyncio
async def test_mimo_client_init():
    client = MiMoClient(api_key="test_key")
    assert client.api_key == "test_key"

@pytest.mark.asyncio
async def test_mimo_client_generate():
    client = MiMoClient(api_key="test_key")
    # Mock test - verify method exists
    assert hasattr(client, 'generate')
import pytest
import requests
import logging


logging.basicConfig(level=logging.INFO)
log = logging.getLogger(__name__)

@pytest.fixture(scope="session")
def base_url():
    return "https://reqres.in/api/users"

@pytest.fixture(scope="session")
def setup_api_session():
    log.info("Setting up api session")
    auth_token = "reqres-free-v1"

    session = requests.Session()
    session.headers.update(
        {
            "Authorization": f"Bearer {auth_token}",
            "Content-Type": "application/json",
            "User-Agent": "Client",
            "Accept": "*/*",
            "x-api-key": "reqres-free-v1"
        }
    )

    yield session
    log.info("Tearing down api session")
    session.close()
    log.info("Session closed")
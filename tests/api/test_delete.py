import logging


log = logging.getLogger(__name__)

def test_delete_user(setup_api_session, base_url):
    user_id = 2

    endpoint = f"{base_url}/{user_id}"
    log.info(f"Sending GET request to: {endpoint}")

    response = setup_api_session.delete(endpoint)
    response_status_code = response.status_code

    assert response_status_code == 204
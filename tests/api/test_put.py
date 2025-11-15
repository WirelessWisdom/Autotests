import logging


log = logging.getLogger(__name__)

def test_update_user(setup_api_session, base_url):
    payload = {
        "first_name": "Johnny",
        "last_name": "Mnemonic"
    }

    user_id = 2

    endpoint = f"{base_url}/{user_id}"
    log.info(f"Sending PUT request to: {endpoint}")

    response = setup_api_session.put(endpoint, json=payload)
    response_status_code = response.status_code
    response_body = response.json()

    assert response_status_code == 200
    assert response_body["first_name"] == payload["first_name"]
    assert response_body["last_name"] == payload["last_name"]

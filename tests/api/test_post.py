import logging


log = logging.getLogger(__name__)

def test_create_user(setup_api_session, base_url):
    payload = {
        "id": 77,
        "first_name": "John",
        "last_name": "Snow",
        "email": "john_snow@gmail.com"
    }

    log.info(f"Sending POST request to: {base_url}")
    response = setup_api_session.post(base_url, json=payload)
    response_status_code = response.status_code
    response_body = response.json()

    assert response_status_code == 201
    assert response_body["id"] == payload["id"]
    assert response_body["first_name"] == payload["first_name"]
    assert response_body["last_name"] == payload["last_name"]
    assert response_body["email"] == payload["email"]


    '''
    The commented below code is irrelevant due to mock on api side
    '''
    # log.info(f"Sending GET request to: {base_url}/{payload["id"]} to verify that created user us returned")
    # get_response = setup_api_session.get(f"{base_url}/{payload["id"]}")
    # get_response_body = get_response.json()
    # assert get_response_body["data"]["id"] == payload["id"]
    # assert get_response_body["data"]["first_name"] == payload["first_name"]
    # assert get_response_body["data"]["last_name"] == payload["last_name"]
    # assert get_response_body["data"]["email"] == payload["email"]




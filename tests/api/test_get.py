import logging


log = logging.getLogger(__name__)

def test_get_one_user(setup_api_session, base_url):
    user_id = 2

    endpoint = f"{base_url}/{user_id}"
    log.info(f"Sending GET request to: {endpoint}")

    response = setup_api_session.get(endpoint)
    response_status_code = response.status_code
    response_body = response.json()

    assert response_status_code == 200
    assert response_body["data"]["id"] == user_id
    assert response_body["data"]["first_name"] == "Janet"
    assert response_body["data"]["email"] == "janet.weaver@reqres.in"



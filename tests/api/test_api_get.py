# APIRequestContext
# https://playwright.dev/python/docs/api/class-apirequestcontext#api-request-context-get

import os
from playwright.sync_api import Playwright, expect
from dotenv import load_dotenv

load_dotenv()


def test_api_get_request(playwright: Playwright):
    request = playwright.request.new_context()
    response = request.get("https://jsonplaceholder.typicode.com/posts/1")
    
    print("Status Code:", response.status)
    # assert response.ok # True if status is 2xx
    assert response.status == 200
    json_data = response.json()
    print("Response JSON:", json_data)
    assert json_data["id"] == 1

    request.dispose()
    print("Test completed successfully")


def test_api_get_request2(playwright: Playwright):
    request = playwright.request.new_context(
        extra_http_headers={
            "Accept": "application/json",
            # "Authorization": "Bearer YOUR_ACCESS_TOKEN"
            "x-api-key": os.getenv("REGRES_API_KEY"),
        }
    )
    response = request.get("https://reqres.in/api/users?page=2")
    print("Status Code:", response.status)
    # assert response.ok # True if status is 2xx
    assert response.status == 200
    json_data = response.json()
    print("Response JSON:", json_data)
    
    assert json_data["data"][1]["first_name"] == "Lindsay"
    assert json_data["data"][3]["last_name"] == "Fields"

    request.dispose()
    print("Test completed successfully")

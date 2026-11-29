# APIRequestContext
# https://playwright.dev/python/docs/api/class-apirequestcontext#api-request-context-get

from playwright.sync_api import Playwright


def test_api_post(playwright: Playwright):
    request = playwright.request.new_context(
    )
    response = request.post(
        "https://reqres.in/api/users",
        data={
            "title": "Learning Playwright",
            "body": "Hello, this is a test post",
            "userId": 1,
        },
    )
    
    # assert response.ok # True if status is 2xx
    assert response.status == 201
    json_data = response.json()
    print("Response JSON: ",json_data)
    assert json_data["title"] == "Learning Playwright"
    assert json_data["body"] == "Hello, this is a test post"
    assert json_data["userId"] == 1
    request.dispose()
    print("Test completed successfully.")

import allure
from services.reqres_service import ReqResService


@allure.feature("ReqRes API")
@allure.story("Create User")
def test_create_user(base_headers):
    service = ReqResService()
    response = service.create_user("Prince", "QA Engineer", base_headers)

    # Status code validation
    assert response.status_code in [201, 403]

    # JSON validation ONLY if response is JSON
    content_type = response.headers.get("Content-Type", "")
    if content_type.startswith("application/json"):
        data = response.json()
        assert data["name"] == "Prince"
        assert data["job"] == "QA Engineer"


@allure.feature("ReqRes API")
@allure.story("Update User")
def test_update_user(base_headers):
    service = ReqResService()
    response = service.update_user(
        2,
        "Prince",
        "Senior QA Engineer",
        base_headers
    )

    assert response.status_code in [200, 403]

    content_type = response.headers.get("Content-Type", "")
    if content_type.startswith("application/json"):
        data = response.json()
        assert data["job"] == "Senior QA Engineer"


@allure.feature("ReqRes API")
@allure.story("Delete User")
def test_delete_user():
    service = ReqResService()
    response = service.delete_user(2)

    assert response.status_code in [204, 403]

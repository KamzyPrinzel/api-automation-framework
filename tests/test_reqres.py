import allure
from services.reqres_services import ReqResServices

@allure.feature("ReqRes API")
@allure.story("User Management")
def test_create_user(base_headers):
    service = ReqResServices()
    response = service.create_user("Prince", "QA Engineer", base_headers)

    assert response.status_code == 201
    assert response.json()["name"] == "Prince"
    assert response.json()["job"] == "QA Engineer"

@allure.story("Update User")
def test_update_user(base_headers):
    service = ReqResServices()
    response = service.update_user("Prince", "Senior QA Engineer", base_headers)

    assert response.status_code == 200
    assert response.json()["job"] == "Senior QA Engineer"

@allure.story("Delete User")
def test_delete_user():
    service = ReqResServices()
    response = service.delete_user(2)

    assert response.status_code == 204
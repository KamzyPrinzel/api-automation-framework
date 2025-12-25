import allure
from services.store_services import StoreServices

@allure.feature("Store API")
@allure.story("All Products")
def test_get_all_products():
    service = StoreServices()
    response = service.get_all_products()

    assert response.status_code == 200
    assert isinstance(response.json(), list)

@allure.story("Single Product")
def test_single_product():
    service = StoreServices()
    response = service.get_single_products()

    assert response.status_code == 200
    assert response.json()["id"] == 1
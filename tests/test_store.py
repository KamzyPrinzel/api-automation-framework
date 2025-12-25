import allure
from services.store_service import StoreService

@allure.feature("Store API")
@allure.story("All Products")
def test_get_all_products():
    service = StoreService()
    response = service.get_all_products()

    assert response.status_code == 200
    assert isinstance(response.json(), list)

@allure.story("Single Product")
def test_single_product():
    service = StoreService()
    response = service.get_single_products(1)

    assert response.status_code == 200
    assert response.json()["id"] == 1
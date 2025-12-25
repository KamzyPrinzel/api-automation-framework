import allure
from services.brewery_services import BreweryServices

@allure.feature("Brewery API")
@allure.story("Bewery API")
def test_get_all_breweries():
    service = BreweryServices()
    response = service.get_breweries()

    assert response.status_code == 200
    assert isinstance(response.json(), list) 

def test_get_brewery_by_city():
    service = BreweryServices()
    response = service.get_brewery_by_city("lagos")

    assert response.status_code == 200
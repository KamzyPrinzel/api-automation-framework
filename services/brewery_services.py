from services.base_services import BaseServices
from utils.config import Config

class BreweryServices(BaseServices):

    def get_breweries(self):
        return self.get(Config.brewery_base_url)
    
    def get_brewery_by_city(self, city):
        return self.get(f"{Config.brewery_base_url}?by_city={city}")
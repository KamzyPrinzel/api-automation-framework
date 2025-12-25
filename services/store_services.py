from services.base_services import BaseServices
from utils.config import Config

class StoreServices(BaseServices):

    def get_all_products(self):
        return self.get(f"{Config.store_base_url}/products")
    
    def get_single_products(self, product_id):
        return self.get(f"{Config.store_base_url}/products/{product_id}")
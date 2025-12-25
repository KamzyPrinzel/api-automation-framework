from services.base_services import BaseServices
from utils.config import Config

class ReqResServices(BaseServices):

    def get_users(self):
        return self.get(f"{Config.reqres_base_url}/users?page=2")
    
    def create_user(self, name, job):
        payload = {
            "name": name,
            "job": job
        }
        return self.post (f"{Config.reqres_base_url}/users", payload)
    
    def update_user(self, user_id, name, job):
        payload = {
            "name": name,
            "job": job
        }
        return self.put(f"{Config.reqres_base_url}/users/{user_id}", payload)
    
    def delete_user(self, user_id):
        return self.delete(f"{Config.reqres_base_url}/users/{user_id}")
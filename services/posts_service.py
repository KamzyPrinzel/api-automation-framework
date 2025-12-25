from services.base_service import BaseService
from utils.config import Config

class PostService(BaseService):

    def get_post(self):
        return self.get(f"{Config.posts_base_url}/posts")
    
    def get_single_post(self, post_id):
        return self.get(f"{Config.posts_base_url}/posts/{post_id}")
    
    def create_post(self, title, body, user_id, headers):
        payload = {
            "title": title,
            "body": body, 
            "user_id": user_id
        }
        return self.post(f"{Config.posts_base_url}/posts", payload, headers)
    
    def update_post(self, post_id, title, headers):
        payload = {
            "title": title
        }
        return self.put(f"{Config.posts_base_url}/posts/{post_id}",payload, headers)
    
    def delete_post(self, post_id):
        return self.delete(f"{Config.posts_base_url}/posts/{post_id}")
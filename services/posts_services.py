from services.base_services import BaseServices
from utils.config import Config

class PostService(BaseServices):

    def get_post(self):
        return self.get(f"{Config.posts_base_url}/posts")
    
    def get_single_post(self, post_id):
        return self.get(f"{Config.posts_base_url}/posts/{post_id}")
    
    def create_post(self, title, body, user_id):
        payload = {
            "title": title,
            "body": body, 
            "user_id": user_id
        }
        return self.post(f"{Config.posts_base_url}/posts", payload)
    
    def update_post(self, post_id, title):
        payload = {
            "title": title
        }
        return self.put(f"{Config.posts_base_url}/posts/{post_id}")
    
    def delete_post(self, post_id):
        return self.delete(f"{Config.posts_base_url}/posts/{post_id}")
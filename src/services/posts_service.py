import requests
from src.config.config import BASE_URL


class PostsService:

    def get_all_posts(self):
        return requests.get(f"{BASE_URL}/posts")

    def get_post_by_id(self, post_id):
        return requests.get(f"{BASE_URL}/posts/{post_id}")

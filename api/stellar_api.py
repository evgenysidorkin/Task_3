import uuid
import requests
from data.urls import Urls

class StellarApi:
    def __init__(self):
        self.base_url = Urls.API

    def register_user(self, email=None, password="Test123456", name="Test User"):
        if email is None:
            email = f"test_{uuid.uuid4().hex[:8]}@test.ru"
        response = requests.post(
            f"{self.base_url}/auth/register",
            json={"email": email, "password": password, "name": name},
        )
        response.raise_for_status()
        body = response.json()
        return {
            "email": email,
            "password": password,
            "name": name,
            "access_token": body["accessToken"],
            "refresh_token": body["refreshToken"],
        }

    def delete_user(self, access_token):
        response = requests.delete(
            f"{self.base_url}/auth/user",
            headers={"Authorization": access_token},
        )
        response.raise_for_status()
        return response.json()

# AI assistant logic for the application
import requests

class Assistant:
    def __init__(self, base_url, api_key):
        self.base_url = base_url
        self.api_key = api_key

    def query(self, prompt):
        response = requests.post(self.base_url, json={'prompt': prompt}, headers={'Authorization': f'Bearer {self.api_key}'})
        return response.json()
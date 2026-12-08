"""Программа для обращения к API GitHub"""

import requests

response = requests.get("https://api.github.com")
print(response.json())

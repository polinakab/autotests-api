import httpx
from httpx import request


# files = {"file": ("example.txt", open("requirements.txt", "rb"))}
# response = httpx.post("https://httpbin.org/post", files=files)
#
# print(response.json())
#
# Client=httpx.Client(headers={"Authorization":"Berar my secret token"})
# response = Client.get("https://httpbin.org/get")
#
# print(response.json())

try:
    response = httpx.get("https://jsonplaceholder.typicode.com/invalid-url")
    response.raise_for_status()
except httpx.HTTPStatusError as e:
    print(f"Ошибка запроса: {e}")
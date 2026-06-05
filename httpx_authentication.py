import httpx

login_payload = {
  "email": "user@example.com",
  "password": "string"
}

login_response = httpx.post("http://localhost:8000/api/v1/authentication/login", json=login_payload)
login_response_data = login_response.json()


print (login_response.status_code)
print (login_response_data)

auth = {
    "Authorization": f"Bearer {login_response_data['token']['accessToken']}"
}

my_user= httpx.get("http://localhost:8000/api/v1/users/me", headers=auth)
my_user_data = my_user.json()
print (my_user.status_code)
print (my_user_data)
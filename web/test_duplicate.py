import requests
import json

# Test 1: Register new user
url = "http://localhost:5001/api/register"
data = {
    "email": "newuser@example.com",
    "password": "test123456",
    "name": "New User"
}

try:
    response = requests.post(url, json=data)
    print(f"Test 1 - Register new user:")
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.text}")
    print()
    
    # Test 2: Try to register same email again
    response2 = requests.post(url, json=data)
    print(f"Test 2 - Register duplicate email:")
    print(f"Status Code: {response2.status_code}")
    print(f"Response: {response2.text}")
    
except Exception as e:
    print(f"Error: {e}")

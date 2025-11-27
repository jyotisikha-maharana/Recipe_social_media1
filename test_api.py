"""
Quick API testing script
Run this after starting the server: python manage.py runserver
"""
import requests
import json

BASE_URL = "http://127.0.0.1:8000"

def print_response(title, response):
    print(f"\n{'='*50}")
    print(f"{title}")
    print(f"{'='*50}")
    print(f"Status: {response.status_code}")
    try:
        print(f"Response: {json.dumps(response.json(), indent=2)}")
    except:
        print(f"Response: {response.text}")

def test_api():
    print("Starting API Tests...")
    
    # 1. Test server is running
    try:
        response = requests.get(f"{BASE_URL}/api/recipes/recipes/")
        print_response("1. Test Server (List Recipes)", response)
    except requests.exceptions.ConnectionError:
        print("ERROR: Server is not running!")
        print("Please run: python manage.py runserver")
        return
    
    # 2. Register a Seller
    seller_data = {
        "username": "test_seller",
        "email": "seller@test.com",
        "password": "testpass123",
        "password2": "testpass123",
        "role": "seller"
    }
    response = requests.post(f"{BASE_URL}/api/accounts/users/register/", json=seller_data)
    print_response("2. Register Seller", response)
    
    if response.status_code == 201:
        seller_token = response.json().get('token')
        seller_headers = {"Authorization": f"Token {seller_token}"}
        
        # 3. Create a Recipe
        recipe_data = {
            "title": "Chocolate Chip Cookies",
            "description": "Delicious homemade chocolate chip cookies",
            "ingredients": "2 cups flour, 1 cup sugar, 1/2 cup butter, 1 cup chocolate chips",
            "instructions": "Mix ingredients, form cookies, bake at 375°F for 10 minutes"
        }
        response = requests.post(
            f"{BASE_URL}/api/recipes/recipes/",
            json=recipe_data,
            headers=seller_headers
        )
        print_response("3. Create Recipe (Seller)", response)
        recipe_id = response.json().get('id') if response.status_code == 201 else None
        
        # 4. List Recipes
        response = requests.get(f"{BASE_URL}/api/recipes/recipes/")
        print_response("4. List All Recipes", response)
        
        # 5. Register a Customer
        customer_data = {
            "username": "test_customer",
            "email": "customer@test.com",
            "password": "testpass123",
            "password2": "testpass123",
            "role": "customer"
        }
        response = requests.post(f"{BASE_URL}/api/accounts/users/register/", json=customer_data)
        print_response("5. Register Customer", response)
        
        if response.status_code == 201:
            customer_token = response.json().get('token')
            customer_headers = {"Authorization": f"Token {customer_token}"}
            
            # 6. Rate the Recipe
            if recipe_id:
                rating_data = {
                    "rating": 5,
                    "comment": "Amazing cookies! Best recipe ever!"
                }
                response = requests.post(
                    f"{BASE_URL}/api/recipes/recipes/{recipe_id}/rate/",
                    json=rating_data,
                    headers=customer_headers
                )
                print_response("6. Rate Recipe (Customer)", response)
            
            # 7. Get Recipe Ratings
            if recipe_id:
                response = requests.get(f"{BASE_URL}/api/recipes/recipes/{recipe_id}/ratings/")
                print_response("7. Get Recipe Ratings", response)
            
            # 8. Get Current User
            response = requests.get(f"{BASE_URL}/api/accounts/users/me/", headers=customer_headers)
            print_response("8. Get Current User", response)
    
    print("\n" + "="*50)
    print("API Testing Complete!")
    print("="*50)

if __name__ == "__main__":
    test_api()


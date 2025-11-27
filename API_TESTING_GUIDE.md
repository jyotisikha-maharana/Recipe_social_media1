# API Testing Guide

## Setup Instructions

### 1. Install Dependencies
```bash
cd recipe_social
pip install -r requirements.txt
```

### 2. Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 3. Create Superuser (Optional - for admin access)
```bash
python manage.py createsuperuser
```

### 4. Start Development Server
```bash
python manage.py runserver
```

The API will be available at: `http://127.0.0.1:8000/`

---

## API Endpoints

### Authentication Endpoints

#### 1. Register a User
**POST** `/api/accounts/users/register/`

**Body (JSON):**
```json
{
  "username": "john_doe",
  "email": "john@example.com",
  "password": "securepassword123",
  "password2": "securepassword123",
  "role": "customer"  // or "seller"
}
```

**Response:**
```json
{
  "user": {
    "id": 1,
    "username": "john_doe",
    "email": "john@example.com",
    "role": "customer",
    "date_joined": "2025-11-27T12:00:00Z"
  },
  "token": "abc123def456..."
}
```

#### 2. Login
**POST** `/api/accounts/users/login/`

**Body (JSON):**
```json
{
  "username": "john_doe",
  "password": "securepassword123"
}
```

**Response:**
```json
{
  "user": {...},
  "token": "abc123def456..."
}
```

#### 3. Get Current User
**GET** `/api/accounts/users/me/`

**Headers:**
```
Authorization: Token abc123def456...
```

---

### Recipe Endpoints

#### 1. List All Recipes
**GET** `/api/recipes/recipes/`

**Response:**
```json
[
  {
    "id": 1,
    "title": "Chocolate Cake",
    "description": "Delicious chocolate cake recipe",
    "ingredients": "flour, sugar, cocoa, eggs",
    "instructions": "Mix ingredients and bake",
    "image": "/media/recipes/cake.jpg",
    "seller": {...},
    "average_rating": 4.5,
    "created_at": "2025-11-27T12:00:00Z"
  }
]
```

#### 2. Create Recipe (Seller Only)
**POST** `/api/recipes/recipes/`

**Headers:**
```
Authorization: Token abc123def456...
Content-Type: multipart/form-data
```

**Body (Form Data):**
- `title`: "Chocolate Cake"
- `description`: "Delicious chocolate cake recipe"
- `ingredients`: "flour, sugar, cocoa, eggs"
- `instructions`: "Mix ingredients and bake at 350°F"
- `image`: (file upload - optional)

#### 3. Get Recipe Details
**GET** `/api/recipes/recipes/{id}/`

#### 4. Update Recipe (Owner Only)
**PUT/PATCH** `/api/recipes/recipes/{id}/`

#### 5. Delete Recipe (Owner Only)
**DELETE** `/api/recipes/recipes/{id}/`

#### 6. Rate a Recipe (Customer Only)
**POST** `/api/recipes/recipes/{id}/rate/`

**Headers:**
```
Authorization: Token abc123def456...
```

**Body (JSON):**
```json
{
  "rating": 5,
  "comment": "Amazing recipe!"
}
```

#### 7. Get Recipe Ratings
**GET** `/api/recipes/recipes/{id}/ratings/`

---

### Rating Endpoints

#### 1. List My Ratings
**GET** `/api/recipes/ratings/`

**Headers:**
```
Authorization: Token abc123def456...
```

#### 2. Create Rating
**POST** `/api/recipes/ratings/`

**Body (JSON):**
```json
{
  "recipe": 1,
  "rating": 5,
  "comment": "Great recipe!"
}
```

---

## Testing with cURL

### Register a Seller
```bash
curl -X POST http://127.0.0.1:8000/api/accounts/users/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "chef_john",
    "email": "chef@example.com",
    "password": "password123",
    "password2": "password123",
    "role": "seller"
  }'
```

### Login
```bash
curl -X POST http://127.0.0.1:8000/api/accounts/users/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "chef_john",
    "password": "password123"
  }'
```

### Create Recipe (Replace TOKEN with actual token)
```bash
curl -X POST http://127.0.0.1:8000/api/recipes/recipes/ \
  -H "Authorization: Token YOUR_TOKEN_HERE" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Pasta Carbonara",
    "description": "Classic Italian pasta dish",
    "ingredients": "pasta, eggs, bacon, parmesan",
    "instructions": "Cook pasta, mix with eggs and bacon"
  }'
```

### List Recipes
```bash
curl http://127.0.0.1:8000/api/recipes/recipes/
```

---

## Testing with Postman

1. **Import Collection**: Create a new collection in Postman
2. **Set Environment Variables**:
   - `base_url`: `http://127.0.0.1:8000`
   - `token`: (will be set after login)

3. **Test Flow**:
   - Register a seller user
   - Login and save the token
   - Create a recipe (use the token in Authorization header)
   - Register a customer user
   - Login as customer
   - Rate the recipe

---

## Testing with Python Requests

```python
import requests

BASE_URL = "http://127.0.0.1:8000"

# Register
response = requests.post(f"{BASE_URL}/api/accounts/users/register/", json={
    "username": "test_seller",
    "email": "seller@test.com",
    "password": "test123",
    "password2": "test123",
    "role": "seller"
})
token = response.json()['token']
headers = {"Authorization": f"Token {token}"}

# Create Recipe
recipe_data = {
    "title": "Test Recipe",
    "description": "A test recipe",
    "ingredients": "ingredient1, ingredient2",
    "instructions": "Mix and cook"
}
response = requests.post(
    f"{BASE_URL}/api/recipes/recipes/",
    json=recipe_data,
    headers=headers
)
print(response.json())
```

---

## Admin Panel

Access Django admin at: `http://127.0.0.1:8000/admin/`

Login with superuser credentials to manage users, recipes, and ratings.

---

## Common Issues

1. **Migration Error**: Run `python manage.py makemigrations` then `python manage.py migrate`
2. **Token Authentication**: Make sure to include `Authorization: Token <your_token>` header
3. **Permission Denied**: Check user role (sellers create recipes, customers rate)
4. **CORS Error**: CORS is enabled for all origins in development


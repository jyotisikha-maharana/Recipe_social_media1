# Quick Start Guide - Recipe Social Media API

## Step 1: Install Dependencies

```bash
cd recipe_social
pip install -r requirements.txt
```

## Step 2: Set Up Database

```bash
python manage.py makemigrations
python manage.py migrate
```

## Step 3: Create Superuser (Optional)

```bash
python manage.py createsuperuser
```

## Step 4: Start the Server

```bash
python manage.py runserver
```

Server will run at: **http://127.0.0.1:8000/**

## Step 5: Test the API

### Quick Test with Browser:
- Visit: `http://127.0.0.1:8000/api/recipes/recipes/` (should return empty list `[]`)
- Visit: `http://127.0.0.1:8000/admin/` (login with superuser)

### Test with cURL or Postman:

1. **Register a Seller:**
```bash
curl -X POST http://127.0.0.1:8000/api/accounts/users/register/ \
  -H "Content-Type: application/json" \
  -d '{"username":"chef1","email":"chef@test.com","password":"test123","password2":"test123","role":"seller"}'
```

2. **Login and get token:**
```bash
curl -X POST http://127.0.0.1:8000/api/accounts/users/login/ \
  -H "Content-Type: application/json" \
  -d '{"username":"chef1","password":"test123"}'
```

3. **Create a Recipe (use token from login):**
```bash
curl -X POST http://127.0.0.1:8000/api/recipes/recipes/ \
  -H "Authorization: Token YOUR_TOKEN_HERE" \
  -H "Content-Type: application/json" \
  -d '{"title":"Pasta","description":"Yummy pasta","ingredients":"pasta, sauce","instructions":"Cook and serve"}'
```

4. **List Recipes:**
```bash
curl http://127.0.0.1:8000/api/recipes/recipes/
```

## Available Endpoints

- **Accounts:**
  - `POST /api/accounts/users/register/` - Register new user
  - `POST /api/accounts/users/login/` - Login
  - `GET /api/accounts/users/me/` - Get current user (requires auth)

- **Recipes:**
  - `GET /api/recipes/recipes/` - List all recipes
  - `POST /api/recipes/recipes/` - Create recipe (seller only)
  - `GET /api/recipes/recipes/{id}/` - Get recipe details
  - `POST /api/recipes/recipes/{id}/rate/` - Rate recipe (customer only)
  - `GET /api/recipes/recipes/{id}/ratings/` - Get recipe ratings

See `API_TESTING_GUIDE.md` for detailed documentation.


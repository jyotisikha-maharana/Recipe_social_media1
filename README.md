# Recipe Social Media API

A Django REST Framework API for a recipe sharing platform with role-based access (Sellers create recipes, Customers rate them).

## 🚀 Quick Start

### Prerequisites
- Python 3.11+
- pip

### Installation & Setup

#### Option 1: Automated Setup (Windows)
```bash
setup_and_test.bat
```

#### Option 2: Automated Setup (Linux/Mac)
```bash
chmod +x setup_and_test.sh
./setup_and_test.sh
```

#### Option 3: Manual Setup
```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Create migrations
python manage.py makemigrations

# 3. Apply migrations
python manage.py migrate

# 4. Create superuser (optional)
python manage.py createsuperuser
```

### Running the Server

```bash
python manage.py runserver
```

Server will start at: **http://127.0.0.1:8000/**

## 🧪 Testing the API

### Option 1: Automated Test Script
```bash
# In a new terminal (while server is running)
python test_api.py
```

### Option 2: Manual Testing with cURL

1. **Register a Seller:**
```bash
curl -X POST http://127.0.0.1:8000/api/accounts/users/register/ \
  -H "Content-Type: application/json" \
  -d "{\"username\":\"chef1\",\"email\":\"chef@test.com\",\"password\":\"test123\",\"password2\":\"test123\",\"role\":\"seller\"}"
```

2. **Login:**
```bash
curl -X POST http://127.0.0.1:8000/api/accounts/users/login/ \
  -H "Content-Type: application/json" \
  -d "{\"username\":\"chef1\",\"password\":\"test123\"}"
```

3. **Create Recipe (replace TOKEN):**
```bash
curl -X POST http://127.0.0.1:8000/api/recipes/recipes/ \
  -H "Authorization: Token YOUR_TOKEN_HERE" \
  -H "Content-Type: application/json" \
  -d "{\"title\":\"Pasta\",\"description\":\"Yummy pasta\",\"ingredients\":\"pasta, sauce\",\"instructions\":\"Cook and serve\"}"
```

4. **List Recipes:**
```bash
curl http://127.0.0.1:8000/api/recipes/recipes/
```

### Option 3: Using Postman

1. Import the API endpoints
2. Set base URL: `http://127.0.0.1:8000`
3. Register → Login → Get Token → Use Token in Authorization header

See `API_TESTING_GUIDE.md` for detailed documentation.

## 📁 Project Structure

```
recipe_social/
├── manage.py
├── requirements.txt
├── .env
├── Dockerfile
├── accounts/          # User management (Customer/Seller roles)
├── recipes/           # Recipe & Rating models
├── common/            # Utilities (email, S3)
├── scheduler/         # Celery beat tasks
└── recipe_social/     # Main Django config
```

## 🔑 Key Features

- **Role-Based Access**: Sellers create recipes, Customers rate them
- **Token Authentication**: REST API with token-based auth
- **Image Upload**: Recipe images with automatic compression (Celery)
- **Rating System**: Customers can rate recipes (1-5 stars)
- **Scheduled Tasks**: Daily emails, weekly S3 backups (Celery Beat)

## 📚 API Endpoints

### Authentication
- `POST /api/accounts/users/register/` - Register new user
- `POST /api/accounts/users/login/` - Login and get token
- `GET /api/accounts/users/me/` - Get current user

### Recipes
- `GET /api/recipes/recipes/` - List all recipes
- `POST /api/recipes/recipes/` - Create recipe (Seller only)
- `GET /api/recipes/recipes/{id}/` - Get recipe details
- `POST /api/recipes/recipes/{id}/rate/` - Rate recipe (Customer only)
- `GET /api/recipes/recipes/{id}/ratings/` - Get recipe ratings

## 🛠️ Development

### Admin Panel
Access at: `http://127.0.0.1:8000/admin/`

### Environment Variables
Edit `.env` file for:
- Database configuration
- Email settings
- AWS S3 credentials
- Celery/Redis settings

## 📖 Documentation

- `QUICK_START.md` - Quick setup guide
- `API_TESTING_GUIDE.md` - Detailed API documentation

## 🐳 Docker (Optional)

```bash
docker build -t recipe-social .
docker run -p 8000:8000 recipe-social
```

## 📝 License

This project is for educational purposes.


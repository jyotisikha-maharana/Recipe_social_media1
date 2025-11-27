# Next Steps - Testing Your API

## ✅ What's Been Created

Your Django Recipe Social Media API is now fully set up with:
- ✅ User authentication (Customer/Seller roles)
- ✅ Recipe CRUD operations
- ✅ Rating system
- ✅ Token-based authentication
- ✅ Image upload support
- ✅ Celery tasks for image compression
- ✅ Scheduled tasks (email, S3 backup)
- ✅ API endpoints ready for testing

## 🚀 How to Test the API

### Step 1: Install Dependencies
```bash
cd recipe_social
pip install -r requirements.txt
```

### Step 2: Set Up Database
```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 3: Create Superuser (Optional - for admin panel)
```bash
python manage.py createsuperuser
```

### Step 4: Start the Server
```bash
python manage.py runserver
```

You should see:
```
Starting development server at http://127.0.0.1:8000/
```

### Step 5: Test the API

#### Option A: Use the Test Script (Easiest)
Open a **new terminal** and run:
```bash
cd recipe_social
python test_api.py
```

This will automatically:
- Register a seller
- Create a recipe
- Register a customer
- Rate the recipe
- Show all responses

#### Option B: Test Manually with Browser
1. Visit: `http://127.0.0.1:8000/api/recipes/recipes/`
   - Should return: `[]` (empty list)

2. Visit: `http://127.0.0.1:8000/admin/`
   - Login with superuser credentials

#### Option C: Use Postman
1. Download Postman
2. Create a new collection
3. Import these endpoints:
   - `POST http://127.0.0.1:8000/api/accounts/users/register/`
   - `POST http://127.0.0.1:8000/api/accounts/users/login/`
   - `GET http://127.0.0.1:8000/api/recipes/recipes/`
   - `POST http://127.0.0.1:8000/api/recipes/recipes/`

## 📋 Quick Test Flow

1. **Register Seller:**
   ```json
   POST /api/accounts/users/register/
   {
     "username": "chef_john",
     "email": "chef@example.com",
     "password": "password123",
     "password2": "password123",
     "role": "seller"
   }
   ```
   → Save the `token` from response

2. **Create Recipe:**
   ```json
   POST /api/recipes/recipes/
   Headers: Authorization: Token YOUR_TOKEN
   {
     "title": "Chocolate Cake",
     "description": "Delicious cake",
     "ingredients": "flour, sugar, cocoa",
     "instructions": "Mix and bake"
   }
   ```

3. **Register Customer:**
   ```json
   POST /api/accounts/users/register/
   {
     "username": "foodie",
     "email": "foodie@example.com",
     "password": "password123",
     "password2": "password123",
     "role": "customer"
   }
   ```
   → Save the `token` from response

4. **Rate Recipe:**
   ```json
   POST /api/recipes/recipes/1/rate/
   Headers: Authorization: Token CUSTOMER_TOKEN
   {
     "rating": 5,
     "comment": "Amazing!"
   }
   ```

## 🔍 Verify Everything Works

After running the test script, you should see:
- ✅ Seller registered successfully
- ✅ Recipe created successfully
- ✅ Customer registered successfully
- ✅ Recipe rated successfully
- ✅ All API responses with status 200/201

## 📚 Documentation Files

- `README.md` - Project overview
- `QUICK_START.md` - Quick setup guide
- `API_TESTING_GUIDE.md` - Detailed API documentation
- `test_api.py` - Automated test script

## 🐛 Troubleshooting

**Issue: "ModuleNotFoundError: No module named 'django'"**
- Solution: Run `pip install -r requirements.txt`

**Issue: "No migrations to create"**
- Solution: Make sure you're in the `recipe_social` directory

**Issue: "Port 8000 already in use"**
- Solution: Use `python manage.py runserver 8001` (or another port)

**Issue: "CSRF verification failed"**
- Solution: Make sure you're using Token authentication in headers, not cookies

## 🎯 What to Test

- [ ] User registration (both roles)
- [ ] User login
- [ ] Create recipe (seller only)
- [ ] List recipes (public)
- [ ] Rate recipe (customer only)
- [ ] View ratings
- [ ] Admin panel access

## 📤 Ready for GitHub?

Once everything works, you can push to GitHub:
```bash
git init
git add .
git commit -m "Initial commit: Recipe Social Media API"
git remote add origin YOUR_REPO_URL
git push -u origin main
```

**Don't forget to add `.env` to `.gitignore`** (already done!)

---

Happy Testing! 🎉


#!/bin/bash

echo "========================================"
echo "Recipe Social Media API - Setup Script"
echo "========================================"
echo ""

echo "Step 1: Installing dependencies..."
pip install -r requirements.txt
echo ""

echo "Step 2: Creating database migrations..."
python manage.py makemigrations
echo ""

echo "Step 3: Applying migrations..."
python manage.py migrate
echo ""

echo "Step 4: Creating superuser (optional)..."
echo "Press Ctrl+C to skip"
python manage.py createsuperuser
echo ""

echo "========================================"
echo "Setup Complete!"
echo "========================================"
echo ""
echo "To start the server, run:"
echo "  python manage.py runserver"
echo ""
echo "Then in another terminal, test the API with:"
echo "  python test_api.py"
echo ""


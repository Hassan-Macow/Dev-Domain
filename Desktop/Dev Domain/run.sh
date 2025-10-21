#!/bin/bash

echo "Starting My Blog Django Project..."
echo

# Check if virtual environment exists
if [ ! -d "blog_env" ]; then
    echo "Creating virtual environment..."
    python3 -m venv blog_env
    if [ $? -ne 0 ]; then
        echo "Error creating virtual environment"
        exit 1
    fi
fi

# Activate virtual environment
echo "Activating virtual environment..."
source blog_env/bin/activate

# Install requirements
echo "Installing requirements..."
pip install -r requirements.txt
if [ $? -ne 0 ]; then
    echo "Error installing requirements"
    exit 1
fi

# Run migrations
echo "Running database migrations..."
python manage.py makemigrations
python manage.py migrate

# Create sample data
echo "Creating sample data..."
python manage.py create_sample_data --posts 5

# Start server
echo "Starting development server..."
echo
echo "Your blog is now running at: http://127.0.0.1:8000/"
echo "Admin panel: http://127.0.0.1:8000/admin/"
echo
echo "Press Ctrl+C to stop the server"
echo
python manage.py runserver


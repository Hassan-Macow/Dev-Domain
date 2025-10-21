#!/usr/bin/env python
"""
Setup script for My Blog Django project.
This script helps you set up the development environment.
"""

import os
import sys
import subprocess
import platform

def run_command(command, description):
    """Run a command and handle errors."""
    print(f"\nWorking on: {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"SUCCESS: {description} completed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"ERROR: Error during {description}:")
        print(f"Command: {command}")
        print(f"Error: {e.stderr}")
        return False

def main():
    """Main setup function."""
    print("Setting up My Blog Django Project")
    print("=" * 50)
    
    # Check Python version
    python_version = sys.version_info
    if python_version.major < 3 or (python_version.major == 3 and python_version.minor < 8):
        print("ERROR: Python 3.8 or higher is required!")
        print(f"Current version: {python_version.major}.{python_version.minor}")
        sys.exit(1)
    
    print(f"SUCCESS: Python {python_version.major}.{python_version.minor} detected")
    
    # Create virtual environment
    if not os.path.exists("blog_env"):
        if not run_command("python -m venv blog_env", "Creating virtual environment"):
            sys.exit(1)
    else:
        print("SUCCESS: Virtual environment already exists")
    
    # Determine activation script based on OS
    if platform.system() == "Windows":
        activate_script = "blog_env\\Scripts\\activate"
        pip_command = "blog_env\\Scripts\\pip"
        python_command = "blog_env\\Scripts\\python"
    else:
        activate_script = "source blog_env/bin/activate"
        pip_command = "blog_env/bin/pip"
        python_command = "blog_env/bin/python"
    
    # Install requirements
    if not run_command(f"{pip_command} install -r requirements.txt", "Installing Python packages"):
        sys.exit(1)
    
    # Run migrations
    if not run_command(f"{python_command} manage.py makemigrations", "Creating database migrations"):
        sys.exit(1)
    
    if not run_command(f"{python_command} manage.py migrate", "Applying database migrations"):
        sys.exit(1)
    
    # Create sample data
    if not run_command(f"{python_command} manage.py create_sample_data --posts 5", "Creating sample data"):
        print("WARNING: Sample data creation failed, but you can continue without it")
    
    print("\n" + "=" * 50)
    print("SUCCESS: Setup completed successfully!")
    print("\nNext steps:")
    print("1. Create a superuser account:")
    if platform.system() == "Windows":
        print("   blog_env\\Scripts\\python manage.py createsuperuser")
    else:
        print("   source blog_env/bin/activate")
        print("   python manage.py createsuperuser")
    
    print("\n2. Start the development server:")
    if platform.system() == "Windows":
        print("   blog_env\\Scripts\\python manage.py runserver")
    else:
        print("   source blog_env/bin/activate")
        print("   python manage.py runserver")
    
    print("\n3. Open your browser and visit:")
    print("   http://127.0.0.1:8000/")
    print("   http://127.0.0.1:8000/admin/")
    
    print("\nDocumentation: README.md")
    print("Issues? Check the error messages above")

if __name__ == "__main__":
    main()

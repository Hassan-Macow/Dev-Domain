#!/usr/bin/env python3
"""
Deployment script for Dev Domain blog
"""

import os
import subprocess
import sys

def run_command(command, description):
    """Run a command and handle errors"""
    print(f"🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed:")
        print(f"Error: {e.stderr}")
        return False

def main():
    print("🚀 Starting Dev Domain Blog Deployment Setup...")
    
    # Check if we're in the right directory
    if not os.path.exists('manage.py'):
        print("❌ Please run this script from the project root directory")
        sys.exit(1)
    
    # Install requirements
    if not run_command("pip install -r requirements.txt", "Installing requirements"):
        sys.exit(1)
    
    # Collect static files
    if not run_command("python manage.py collectstatic --noinput", "Collecting static files"):
        sys.exit(1)
    
    # Run migrations
    if not run_command("python manage.py migrate", "Running database migrations"):
        sys.exit(1)
    
    # Create superuser (optional)
    print("\n📝 Would you like to create a superuser? (y/n): ", end="")
    create_superuser = input().lower().strip()
    if create_superuser == 'y':
        run_command("python manage.py createsuperuser", "Creating superuser")
    
    print("\n✅ Deployment setup completed!")
    print("\n🌐 Your blog is ready to deploy!")
    print("\nNext steps:")
    print("1. Choose a deployment platform (Railway, Render, or Heroku)")
    print("2. Push your code to GitHub")
    print("3. Connect your repository to the deployment platform")
    print("4. Set environment variables on the platform")
    print("5. Deploy!")

if __name__ == "__main__":
    main()

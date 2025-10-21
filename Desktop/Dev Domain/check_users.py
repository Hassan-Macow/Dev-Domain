#!/usr/bin/env python
import os
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'blog_project.settings')
django.setup()

from django.contrib.auth.models import User

print("=== EXISTING USERS ===")
users = User.objects.all()

if users:
    for user in users:
        print(f"Username: {user.username}")
        print(f"Email: {user.email}")
        print(f"Is Admin: {user.is_superuser}")
        print(f"Is Staff: {user.is_staff}")
        print(f"Date Joined: {user.date_joined}")
        print("-" * 30)
else:
    print("No users found!")

print(f"\nTotal users: {users.count()}")

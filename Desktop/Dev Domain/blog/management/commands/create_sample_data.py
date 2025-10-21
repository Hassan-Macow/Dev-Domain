from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from django.utils import timezone
from blog.models import Category, Post, Tag, PostTag
import random


class Command(BaseCommand):
    help = 'Create sample data for the blog'

    def add_arguments(self, parser):
        parser.add_argument(
            '--posts',
            type=int,
            default=10,
            help='Number of sample posts to create',
        )

    def handle(self, *args, **options):
        self.stdout.write('Creating sample data...')

        # Create categories
        categories_data = [
            {'name': 'Technology', 'description': 'Latest tech news and tutorials'},
            {'name': 'Programming', 'description': 'Coding tips and programming guides'},
            {'name': 'Web Development', 'description': 'Frontend and backend development'},
            {'name': 'Django', 'description': 'Django framework tutorials and tips'},
            {'name': 'Python', 'description': 'Python programming and best practices'},
            {'name': 'Tutorials', 'description': 'Step-by-step learning guides'},
        ]

        categories = []
        for cat_data in categories_data:
            category, created = Category.objects.get_or_create(
                name=cat_data['name'],
                defaults={'description': cat_data['description']}
            )
            categories.append(category)
            if created:
                self.stdout.write(f'Created category: {category.name}')

        # Create tags
        tags_data = [
            'Django', 'Python', 'Web Development', 'Tutorial', 'Beginner',
            'Advanced', 'API', 'Database', 'Frontend', 'Backend', 'Bootstrap',
            'JavaScript', 'CSS', 'HTML', 'Git', 'Docker', 'AWS', 'Deployment'
        ]

        tags = []
        for tag_name in tags_data:
            tag, created = Tag.objects.get_or_create(name=tag_name)
            tags.append(tag)
            if created:
                self.stdout.write(f'Created tag: {tag.name}')

        # Create or get admin user
        admin_user, created = User.objects.get_or_create(
            username='admin',
            defaults={
                'email': 'admin@example.com',
                'first_name': 'Admin',
                'last_name': 'User',
                'is_staff': True,
                'is_superuser': True
            }
        )
        if created:
            admin_user.set_password('admin123')
            admin_user.save()
            self.stdout.write('Created admin user')

        # Create sample posts
        sample_posts = [
            {
                'title': 'Getting Started with Django: A Complete Beginner\'s Guide',
                'excerpt': 'Learn the fundamentals of Django web development from scratch. This comprehensive guide covers everything you need to know to build your first Django application.',
                'content': '''# Getting Started with Django

Django is a high-level Python web framework that encourages rapid development and clean, pragmatic design. Built by experienced developers, it takes care of much of the hassle of web development, so you can focus on writing your app without needing to reinvent the wheel.

## Why Choose Django?

Django offers several advantages for web development:

- **Rapid Development**: Django was designed to help developers take applications from concept to completion as quickly as possible.
- **Security**: Django takes security seriously and helps developers avoid many common security mistakes.
- **Scalability**: Django can handle high traffic and large amounts of data.
- **Versatility**: Django can build almost any type of website.

## Installation

To get started with Django, you'll need to have Python installed on your system. Django works with Python 3.8 and higher.

```bash
pip install django
```

## Creating Your First Project

Once Django is installed, you can create a new project:

```bash
django-admin startproject myproject
cd myproject
python manage.py runserver
```

This will start the development server, and you can view your site at http://127.0.0.1:8000/.

## Conclusion

Django is an excellent choice for web development, whether you're building a simple blog or a complex web application. Its "batteries included" philosophy means you have access to many built-in features that would take significant time to implement from scratch.

Start building with Django today and discover why it's one of the most popular web frameworks in the world!''',
            },
            {
                'title': 'Building Responsive Web Applications with Bootstrap 5',
                'excerpt': 'Master Bootstrap 5 to create beautiful, responsive web applications that work perfectly on all devices.',
                'content': '''# Building Responsive Web Applications with Bootstrap 5

Bootstrap 5 is the latest version of the world's most popular front-end framework. It provides a comprehensive set of tools for building responsive, mobile-first web applications.

## What's New in Bootstrap 5?

Bootstrap 5 brings several exciting new features:

- **No jQuery Dependency**: Bootstrap 5 is built with vanilla JavaScript
- **New Grid System**: Enhanced grid system with better breakpoints
- **Custom CSS Properties**: More customization options
- **Improved Utilities**: Better spacing, sizing, and positioning utilities

## Getting Started

Include Bootstrap 5 in your project:

```html
<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/js/bootstrap.bundle.min.js"></script>
```

## Grid System

Bootstrap's grid system uses a series of containers, rows, and columns to layout and align content:

```html
<div class="container">
  <div class="row">
    <div class="col-md-6">Column 1</div>
    <div class="col-md-6">Column 2</div>
  </div>
</div>
```

## Components

Bootstrap 5 includes many pre-built components:

- **Navigation**: Navbars, breadcrumbs, pagination
- **Forms**: Input groups, validation, custom controls
- **Buttons**: Various button styles and states
- **Cards**: Flexible content containers
- **Modals**: Dialog boxes and popups

## Best Practices

1. **Mobile First**: Always design for mobile devices first
2. **Use Utilities**: Leverage Bootstrap's utility classes
3. **Customize**: Use CSS custom properties for theming
4. **Accessibility**: Ensure your components are accessible

## Conclusion

Bootstrap 5 makes it easy to create professional, responsive web applications. With its comprehensive component library and utility classes, you can build beautiful interfaces quickly and efficiently.''',
            },
            {
                'title': 'Python Best Practices for Clean Code',
                'excerpt': 'Learn essential Python best practices to write clean, maintainable, and efficient code that follows industry standards.',
                'content': '''# Python Best Practices for Clean Code

Writing clean, maintainable Python code is essential for any serious developer. This guide covers the most important best practices that will make your code more readable, efficient, and professional.

## Code Style and Formatting

### PEP 8 Compliance

Follow PEP 8, the official Python style guide:

```python
# Good
def calculate_total_price(items):
    """Calculate the total price of items."""
    return sum(item.price for item in items)

# Bad
def calculateTotalPrice(items):
    return sum([item.price for item in items])
```

### Use Meaningful Names

Choose descriptive variable and function names:

```python
# Good
user_email = "user@example.com"
def send_welcome_email(user_email):
    pass

# Bad
email = "user@example.com"
def send_email(e):
    pass
```

## Function Design

### Single Responsibility Principle

Each function should do one thing well:

```python
# Good
def validate_email(email):
    """Validate email format."""
    return "@" in email and "." in email.split("@")[1]

def send_email(to, subject, body):
    """Send email to recipient."""
    # Email sending logic
    pass

# Bad
def validate_and_send_email(email, subject, body):
    """Validate email and send it."""
    if "@" in email:
        # Send email logic mixed with validation
        pass
```

## Error Handling

### Use Specific Exceptions

```python
# Good
try:
    result = divide_numbers(a, b)
except ZeroDivisionError:
    print("Cannot divide by zero")
except ValueError as e:
    print(f"Invalid input: {e}")

# Bad
try:
    result = divide_numbers(a, b)
except Exception:
    print("Something went wrong")
```

## Documentation

### Docstrings

Always document your functions and classes:

```python
def calculate_discount(price, discount_percentage):
    """
    Calculate the discounted price.
    
    Args:
        price (float): Original price
        discount_percentage (float): Discount percentage (0-100)
    
    Returns:
        float: Discounted price
    
    Raises:
        ValueError: If discount_percentage is not between 0 and 100
    """
    if not 0 <= discount_percentage <= 100:
        raise ValueError("Discount percentage must be between 0 and 100")
    
    return price * (1 - discount_percentage / 100)
```

## Conclusion

Following these best practices will make your Python code more professional, maintainable, and easier to understand. Remember, clean code is not just about following rules—it's about writing code that your future self and your teammates will thank you for.''',
            },
            {
                'title': 'Database Design Principles for Web Applications',
                'excerpt': 'Master the fundamentals of database design to create efficient, scalable, and maintainable database schemas for your web applications.',
                'content': '''# Database Design Principles for Web Applications

Good database design is crucial for the performance, scalability, and maintainability of web applications. This guide covers the essential principles every developer should know.

## Normalization

### First Normal Form (1NF)
- Each column contains atomic values
- No repeating groups
- Each row is unique

### Second Normal Form (2NF)
- Meets 1NF requirements
- All non-key attributes are fully functionally dependent on the primary key

### Third Normal Form (3NF)
- Meets 2NF requirements
- No transitive dependencies

## Relationships

### One-to-One
```sql
CREATE TABLE users (
    id PRIMARY KEY,
    username VARCHAR(50),
    email VARCHAR(100)
);

CREATE TABLE profiles (
    id PRIMARY KEY,
    user_id UNIQUE REFERENCES users(id),
    bio TEXT,
    avatar_url VARCHAR(255)
);
```

### One-to-Many
```sql
CREATE TABLE categories (
    id PRIMARY KEY,
    name VARCHAR(100)
);

CREATE TABLE posts (
    id PRIMARY KEY,
    title VARCHAR(200),
    content TEXT,
    category_id REFERENCES categories(id)
);
```

### Many-to-Many
```sql
CREATE TABLE posts (
    id PRIMARY KEY,
    title VARCHAR(200)
);

CREATE TABLE tags (
    id PRIMARY KEY,
    name VARCHAR(50)
);

CREATE TABLE post_tags (
    post_id REFERENCES posts(id),
    tag_id REFERENCES tags(id),
    PRIMARY KEY (post_id, tag_id)
);
```

## Indexing Strategy

### Primary Keys
Always use primary keys for unique identification:

```sql
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    username VARCHAR(50) UNIQUE,
    email VARCHAR(100) UNIQUE
);
```

### Foreign Keys
Index foreign keys for better join performance:

```sql
CREATE INDEX idx_posts_category_id ON posts(category_id);
```

### Composite Indexes
Create composite indexes for common query patterns:

```sql
CREATE INDEX idx_posts_status_published ON posts(status, published_at);
```

## Performance Considerations

### Query Optimization
- Use appropriate data types
- Avoid SELECT * in production
- Use LIMIT for large result sets
- Optimize JOIN operations

### Caching Strategy
- Implement query result caching
- Use database query caching
- Consider application-level caching

## Security Best Practices

### Input Validation
- Always validate and sanitize input
- Use parameterized queries
- Implement proper access controls

### Data Protection
- Encrypt sensitive data
- Use secure connection strings
- Implement proper backup strategies

## Conclusion

Good database design is the foundation of any successful web application. By following these principles, you'll create databases that are efficient, scalable, and maintainable. Remember to always consider your specific use case and performance requirements when designing your database schema.''',
            },
            {
                'title': 'Introduction to RESTful API Development',
                'excerpt': 'Learn how to design and build RESTful APIs that are scalable, maintainable, and follow industry best practices.',
                'content': '''# Introduction to RESTful API Development

REST (Representational State Transfer) is an architectural style for designing networked applications. RESTful APIs are the backbone of modern web applications and mobile apps.

## What is REST?

REST is a set of constraints that, when applied to a web service, create a scalable and maintainable architecture:

- **Stateless**: Each request contains all necessary information
- **Client-Server**: Separation of concerns between client and server
- **Cacheable**: Responses can be cached for better performance
- **Uniform Interface**: Consistent interface across all resources

## HTTP Methods

### GET
Retrieve data from the server:

```http
GET /api/posts
GET /api/posts/123
```

### POST
Create new resources:

```http
POST /api/posts
Content-Type: application/json

{
    "title": "New Post",
    "content": "Post content here"
}
```

### PUT
Update existing resources:

```http
PUT /api/posts/123
Content-Type: application/json

{
    "title": "Updated Post",
    "content": "Updated content"
}
```

### DELETE
Remove resources:

```http
DELETE /api/posts/123
```

## API Design Best Practices

### Use Nouns, Not Verbs
```http
# Good
GET /api/users
POST /api/posts

# Bad
GET /api/getUsers
POST /api/createPost
```

### Use Plural Nouns
```http
# Good
GET /api/posts
GET /api/comments

# Bad
GET /api/post
GET /api/comment
```

### Use HTTP Status Codes
```python
# 200 OK
return Response(data, status=200)

# 201 Created
return Response(data, status=201)

# 400 Bad Request
return Response({"error": "Invalid data"}, status=400)

# 404 Not Found
return Response({"error": "Resource not found"}, status=404)
```

## API Versioning

### URL Versioning
```http
GET /api/v1/posts
GET /api/v2/posts
```

### Header Versioning
```http
GET /api/posts
API-Version: v1
```

## Authentication and Authorization

### API Keys
```http
GET /api/posts
Authorization: Bearer your-api-key
```

### JWT Tokens
```http
GET /api/posts
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
```

## Error Handling

### Consistent Error Format
```json
{
    "error": {
        "code": "VALIDATION_ERROR",
        "message": "Invalid input data",
        "details": {
            "email": ["This field is required"],
            "password": ["Password must be at least 8 characters"]
        }
    }
}
```

## Rate Limiting

Implement rate limiting to prevent abuse:

```python
from django_ratelimit.decorators import ratelimit

@ratelimit(key='ip', rate='100/h')
def api_view(request):
    # Your API logic
    pass
```

## Documentation

### OpenAPI/Swagger
Document your API using OpenAPI specification:

```yaml
openapi: 3.0.0
info:
  title: Blog API
  version: 1.0.0
paths:
  /api/posts:
    get:
      summary: List all posts
      responses:
        '200':
          description: Successful response
```

## Testing APIs

### Unit Tests
```python
def test_get_posts():
    response = client.get('/api/posts/')
    assert response.status_code == 200
    assert len(response.data) > 0
```

### Integration Tests
```python
def test_create_post():
    data = {
        'title': 'Test Post',
        'content': 'Test content'
    }
    response = client.post('/api/posts/', data)
    assert response.status_code == 201
    assert response.data['title'] == 'Test Post'
```

## Conclusion

Building RESTful APIs requires careful consideration of design principles, security, and user experience. By following these best practices, you'll create APIs that are robust, scalable, and easy to use. Remember to always document your APIs and test them thoroughly.''',
            }
        ]

        num_posts = options['posts']
        
        for i in range(num_posts):
            if i < len(sample_posts):
                post_data = sample_posts[i]
            else:
                post_data = {
                    'title': f'Sample Blog Post {i + 1}',
                    'excerpt': f'This is a sample blog post number {i + 1}. It contains interesting content about web development and programming.',
                    'content': f'''# Sample Blog Post {i + 1}

This is a sample blog post created for demonstration purposes. It contains various sections and formatting to showcase the blog's capabilities.

## Introduction

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed do eiusmod tempor incididunt ut labore et dolore magna aliqua.

## Main Content

Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat.

### Code Example

```python
def hello_world():
    print("Hello, World!")
    return "Success"
```

## Conclusion

Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur.

---

*This is a sample post created by the management command.*'''
                }

            # Create post
            post = Post.objects.create(
                title=post_data['title'],
                author=admin_user,
                category=random.choice(categories),
                content=post_data['content'],
                excerpt=post_data['excerpt'],
                status='published',
                published_at=timezone.now()
            )

            # Add random tags
            post_tags = random.sample(tags, random.randint(1, 4))
            for tag in post_tags:
                PostTag.objects.get_or_create(post=post, tag=tag)

            self.stdout.write(f'Created post: {post.title}')

        self.stdout.write(
            self.style.SUCCESS(f'Successfully created {num_posts} sample posts!')
        )


# 🚀 Dev Domain Blog - Deployment Guide

## Quick Start (Recommended: Railway)

### 1. Prepare Your Code
```bash
# Run the deployment script
python deploy.py

# Or manually:
pip install -r requirements.txt
python manage.py collectstatic --noinput
python manage.py migrate
```

### 2. Push to GitHub
```bash
git init
git add .
git commit -m "Initial commit - Dev Domain Blog"
git branch -M main
git remote add origin https://github.com/yourusername/dev-domain-blog.git
git push -u origin main
```

### 3. Deploy on Railway
1. Go to [railway.app](https://railway.app)
2. Sign up with GitHub
3. Click "New Project" → "Deploy from GitHub repo"
4. Select your repository
5. Railway will automatically detect Django and set up PostgreSQL
6. Add environment variables:
   - `SECRET_KEY`: Generate a new secret key
   - `DEBUG`: `False`
7. Deploy!

## Alternative Platforms

### Render (Free Tier)
1. Go to [render.com](https://render.com)
2. Connect GitHub account
3. Create "Web Service"
4. Select your repository
5. Configure:
   - **Build Command**: `pip install -r requirements.txt && python manage.py collectstatic --noinput`
   - **Start Command**: `gunicorn blog_project.wsgi:application`
   - **Environment**: Python 3
6. Add PostgreSQL database
7. Set environment variables
8. Deploy!

### Heroku (Paid)
1. Install Heroku CLI
2. Login: `heroku login`
3. Create app: `heroku create dev-domain-blog`
4. Add PostgreSQL: `heroku addons:create heroku-postgresql:hobby-dev`
5. Set config vars: `heroku config:set SECRET_KEY=your-secret-key`
6. Deploy: `git push heroku main`
7. Run migrations: `heroku run python manage.py migrate`

## Environment Variables

Set these in your deployment platform:

```env
SECRET_KEY=your-super-secret-key-here
DEBUG=False
DB_NAME=your-db-name
DB_USER=your-db-user
DB_PASSWORD=your-db-password
DB_HOST=your-db-host
DB_PORT=5432
```

## Custom Domain Setup

### 1. Buy a Domain
- Purchase `devdomain.com` from any registrar
- Point DNS to your deployment platform

### 2. Configure Platform
- **Railway**: Add custom domain in project settings
- **Render**: Add custom domain in service settings
- **Heroku**: Add custom domain in app settings

### 3. Update Django Settings
```python
ALLOWED_HOSTS = [
    'devdomain.com',
    'www.devdomain.com',
    '.railway.app',  # Keep platform domain
]
```

## Post-Deployment Checklist

- [ ] Static files are served correctly
- [ ] Database migrations are applied
- [ ] Admin panel is accessible
- [ ] Contact form works
- [ ] Images upload correctly
- [ ] SSL certificate is active
- [ ] Custom domain is working

## Troubleshooting

### Static Files Not Loading
- Ensure `STATIC_ROOT` is set correctly
- Run `python manage.py collectstatic --noinput`
- Check WhiteNoise configuration

### Database Issues
- Verify PostgreSQL connection string
- Run migrations: `python manage.py migrate`
- Check database permissions

### 500 Errors
- Check logs in your deployment platform
- Verify all environment variables are set
- Ensure `DEBUG=False` in production

## Support

If you need help with deployment:
- Check platform documentation
- Review Django deployment checklist
- Contact support for your chosen platform

---

**Dev Domain Blog** - Built with Django ❤️

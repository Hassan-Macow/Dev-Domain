@echo off
echo Starting My Blog Django Project...
echo.

REM Check if virtual environment exists
if not exist "blog_env" (
    echo Creating virtual environment...
    python -m venv blog_env
    if errorlevel 1 (
        echo Error creating virtual environment
        pause
        exit /b 1
    )
)

REM Activate virtual environment
echo Activating virtual environment...
call blog_env\Scripts\activate.bat

REM Install requirements
echo Installing requirements...
pip install -r requirements.txt
if errorlevel 1 (
    echo Error installing requirements
    pause
    exit /b 1
)

REM Run migrations
echo Running database migrations...
python manage.py makemigrations
python manage.py migrate

REM Create sample data
echo Creating sample data...
python manage.py create_sample_data --posts 5

REM Start server
echo Starting development server...
echo.
echo Your blog is now running at: http://127.0.0.1:8000/
echo Admin panel: http://127.0.0.1:8000/admin/
echo.
echo Press Ctrl+C to stop the server
echo.
python manage.py runserver


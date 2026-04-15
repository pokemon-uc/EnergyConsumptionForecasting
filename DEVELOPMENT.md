# Development Commands

## Running the Application

```bash
# Activate virtual environment
source venv/bin/activate  # On Unix/Mac
venv\Scripts\activate     # On Windows

# Install dependencies
pip install -r requirements.txt

# Run development server
python run.py

# Run with custom port
export PORT=8000 && python run.py
```

## Testing

```bash
# Run all tests
pytest

# Run with coverage report
pytest --cov=app tests/

# Run specific test file
pytest tests/test_api_routes.py::test_create_user

# Run with verbose output
pytest -v

# Run tests in watch mode
ptw  # Requires pytest-watch: pip install pytest-watch
```

## Database

```bash
# Reset database (delete and recreate)
rm *.db
python run.py  # This will create fresh database

# Access database with SQLite
sqlite3 msrit_energy.db
```

## API Testing with cURL

```bash
# Health check
curl http://localhost:5000/health

# List models
curl http://localhost:5000/api/models

# Create user
curl -X POST http://localhost:5000/api/users \
  -H "Content-Type: application/json" \
  -d '{"username":"testuser","email":"test@example.com"}'

# Make prediction
curl -X POST http://localhost:5000/api/predict \
  -H "Content-Type: application/json" \
  -d '{
    "model_type":"household",
    "features":[1.5, 2.3, 4.2],
    "user_id":1
  }'
```

## Code Quality

```bash
# Check code style with black
black app/

# Lint with pylint
pylint app/

# Type checking with mypy
mypy app/
```

## Debugging

```bash
# Run with debug mode enabled
export FLASK_ENV=development
python run.py

# View logs
tail -f *.log

# Test import
python -c "from app import create_app; print('OK')"
```

## Docker

```bash
# Build image
docker build -t msrit-backend .

# Run container
docker run -p 5000:5000 msrit-backend

# Docker Compose (with PostgreSQL)
docker-compose up

# Stop services
docker-compose down
```

## Useful Shortcuts

- Restart Flask: `Ctrl+C` then `python run.py`
- Reset database: Delete `.db` files and restart
- Check Python version: `python --version`
- Show installed packages: `pip list`

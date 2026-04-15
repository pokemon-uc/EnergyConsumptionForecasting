# MSRIT Energy Consumption Forecasting Backend

A professional, scalable backend for energy consumption prediction using Machine Learning.

## Features

- ✨ **RESTful API** - Well-structured REST endpoints for all operations
- 🤖 **ML Integration** - Pre-trained models for household and industry predictions
- 👥 **User Management** - User creation and tracking
- 📊 **Prediction History** - Store and retrieve prediction history
- 🧪 **Testing** - Comprehensive test suite with pytest
- 📝 **Logging** - Built-in logging for debugging
- 🔒 **Error Handling** - Robust error handling and validation
- 🐳 **Docker Ready** - Easily deployable with Docker

## Project Structure

```
msrit/
├── app/                           # Main Flask application package
│   ├── __init__.py               # Application factory
│   ├── models/                   # Database models
│   │   ├── __init__.py
│   │   ├── user.py              # User model
│   │   ├── prediction.py         # Prediction model
│   │   └── prediction_history.py # Prediction history model
│   ├── routes/                   # API routes/endpoints
│   │   ├── __init__.py
│   │   ├── main_routes.py        # Main pages and health check
│   │   ├── prediction_routes.py  # Prediction endpoints
│   │   ├── api_routes.py         # REST API endpoints
│   │   └── utils.py              # Route utilities
│   ├── services/                 # Business logic services
│   │   ├── __init__.py
│   │   ├── prediction_service.py # ML prediction logic
│   │   └── user_service.py       # User management logic
│   └── utils/                    # Utility functions
│       ├── __init__.py
│       ├── validators.py         # Input validation
│       └── decorators.py         # Route decorators
│
├── ml_models/                    # Trained ML models
│   ├── energy_model_house.pkl    # Household model
│   └── energy_model.pkl          # Industry model
│
├── templates/                    # HTML templates
│   ├── homepage.html
│   ├── household_prediction.html
│   ├── household_season.html
│   ├── industry_prediction.html
│   └── industry_season.html
│
├── static/                       # Static files (CSS, JS, images)
│   ├── css/
│   └── js/
│
├── tests/                        # Test suite
│   ├── __init__.py
│   ├── conftest.py              # Pytest configuration
│   ├── test_main_routes.py
│   ├── test_prediction_routes.py
│   └── test_api_routes.py
│
├── config.py                     # Configuration settings
├── run.py                        # Application entry point
├── requirements.txt              # Python dependencies
├── .env                          # Environment variables
├── .gitignore                    # Git ignore rules
└── README.md                     # This file
```

## Installation

### Requirements
- Python 3.8+
- pip or conda
- Virtual environment (recommended)

### Setup Steps

1. **Clone/Navigate to project**
```bash
cd p:\msrit
```

2. **Create virtual environment**
```bash
python -m venv venv
# On Windows:
venv\Scripts\activate
# On Unix/Mac:
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Set environment variables** (optional, defaults are in .env)
```bash
# Copy .env file and modify as needed
# Linux/Mac:
export FLASK_ENV=development
export FLASK_APP=run.py
export PORT=5000

# Windows:
set FLASK_ENV=development
set FLASK_APP=run.py
set PORT=5000
```

5. **Run the application**
```bash
python run.py
```

The application will be available at `http://localhost:5000`

## API Endpoints

### User Management

**Create User**
```http
POST /api/users
Content-Type: application/json

{
  "username": "john_doe",
  "email": "john@example.com"
}
```

**Get User**
```http
GET /api/users/{user_id}
```

**List Users**
```http
GET /api/users?page=1&per_page=10
```

### Predictions

**Make Prediction**
```http
POST /api/predict
Content-Type: application/json

{
  "model_type": "household",
  "features": [1.5, 2.3, 4.2, 5.1],
  "user_id": 1,
  "season": "winter"
}
```

**Get User Predictions**
```http
GET /api/predictions/{user_id}?limit=10
```

### Model Information

**List Available Models**
```http
GET /api/models
```

**API Information**
```http
GET /api/info
```

### Health Check

**Health Status**
```http
GET /health
```

## Usage Examples

### Python
```python
import requests

# Create user
user_response = requests.post('http://localhost:5000/api/users', json={
    'username': 'test_user',
    'email': 'test@example.com'
})
user_id = user_response.json()['user']['id']

# Make prediction
pred_response = requests.post('http://localhost:5000/api/predict', json={
    'model_type': 'household',
    'features': [1.5, 2.3, 4.2, 5.1],
    'user_id': user_id,
    'season': 'winter'
})

print(pred_response.json())
```

### cURL
```bash
# Create user
curl -X POST http://localhost:5000/api/users \
  -H "Content-Type: application/json" \
  -d '{"username":"test_user","email":"test@example.com"}'

# Make prediction
curl -X POST http://localhost:5000/api/predict \
  -H "Content-Type: application/json" \
  -d '{
    "model_type":"household",
    "features":[1.5,2.3,4.2,5.1],
    "user_id":1,
    "season":"winter"
  }'
```

## Testing

Run the test suite:

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=app tests/

# Run specific test file
pytest tests/test_api_routes.py

# Run with verbose output
pytest -v
```

## Configuration

Edit `config.py` to modify:
- Database URI
- Session settings
- Logging levels
- Security settings

Environment variables in `.env`:
- `FLASK_ENV` - Environment (development/testing/production)
- `FLASK_APP` - Entry point (run.py)
- `SECRET_KEY` - Secret key for sessions
- `DATABASE_URL` - Database connection string
- `PORT` - Port to run on

## Database

The application uses SQLite by default (configured in `.env`). 

### Models
- **User** - Stores user information
- **Prediction** - Stores prediction results
- **PredictionHistory** - Tracks changes to predictions

Database is automatically initialized on first run.

## Logging

Logs are output to console. Configure in `config.py`:

```python
# Development
LOG_LEVEL = 'DEBUG'

# Production
LOG_LEVEL = 'WARNING'
```

## Input Validation

All endpoints validate inputs:
- Email format validation
- Feature type and count validation
- Model type validation
- JSON format enforcement (where applicable)

## Error Handling

The application provides consistent error responses:

```json
{
  "error": "Error description",
  "success": false
}
```

HTTP Status Codes:
- `200 OK` - Successful request
- `201 Created` - Resource created
- `400 Bad Request` - Invalid input
- `404 Not Found` - Resource not found
- `500 Internal Server Error` - Server error

## Extending the Application

### Adding New Models

1. Add model file to `ml_models/`
2. Update `PredictionService` in `app/services/prediction_service.py`
3. Add route in `app/routes/api_routes.py`

### Adding New Routes

1. Create route file in `app/routes/`
2. Register blueprint in `app/__init__.py` in `register_blueprints()`
3. Add tests in `tests/`

### Adding New Database Models

1. Create model file in `app/models/`
2. Import in `app/models/__init__.py`
3. Add migrations if using Alembic

## Deployment

### Using Gunicorn
```bash
gunicorn -w 4 -b 0.0.0.0:5000 run:app
```

### Environment Variables for Production
```bash
export FLASK_ENV=production
export SECRET_KEY=your-secure-key
export DATABASE_URL=postgresql://user:password@localhost/dbname
```

## Troubleshooting

**Import errors:**
- Make sure you're in the virtual environment
- Run `pip install -r requirements.txt` again

**Database errors:**
- Delete `.db` files and restart to reset database
- Check `DATABASE_URL` in `.env`

**Model not found:**
- Ensure model files are in `ml_models/` directory
- Check file names match configuration

**Port already in use:**
- Change `PORT` in `.env`
- Or kill process: `lsof -ti:5000 | xargs kill -9`

## Performance Tips

1. Use connection pooling for database
2. Cache model predictions if possible
3. Implement rate limiting for API
4. Use async workers with Gunicorn
5. Monitor logs for bottlenecks

## Security Considerations

- [ ] Add authentication/JWT tokens
- [ ] Implement rate limiting
- [ ] Add input sanitization
- [ ] Use HTTPS in production
- [ ] Keep dependencies updated
- [ ] Use environment variables for secrets
- [ ] Add CSRF protection
- [ ] Validate all user inputs

## Future Enhancements

- [ ] User authentication with JWT
- [ ] API rate limiting
- [ ] Batch prediction support
- [ ] Model versioning
- [ ] Advanced analytics dashboard
- [ ] Webhook support
- [ ] API documentation (Swagger/OpenAPI)
- [ ] Performance monitoring
- [ ] Model retraining pipeline

## Support

For issues or questions, check logs or run tests to debug.

## License

[Your License Here]

---

**Last Updated:** 2024
**Version:** 1.0.0

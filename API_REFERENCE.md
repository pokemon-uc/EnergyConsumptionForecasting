# API Reference - Quick Guide

## 📌 Base URL
```
http://localhost:5000
```

## 🔵 User Endpoints

### Create User
```http
POST /api/users
Content-Type: application/json

{
  "username": "john_doe",
  "email": "john.doe@example.com"
}
```
**Response** (201):
```json
{
  "success": true,
  "user": {
    "id": 1,
    "username": "john_doe",
    "email": "john.doe@example.com",
    "created_at": "2024-01-15T10:30:00",
    "updated_at": "2024-01-15T10:30:00"
  }
}
```

### Get User
```http
GET /api/users/1
```
**Response** (200):
```json
{
  "success": true,
  "user": {
    "id": 1,
    "username": "john_doe",
    "email": "john.doe@example.com",
    "created_at": "2024-01-15T10:30:00",
    "updated_at": "2024-01-15T10:30:00"
  }
}
```

### List Users
```http
GET /api/users?page=1&per_page=10
```
**Response** (200):
```json
{
  "success": true,
  "users": [...],
  "total": 50,
  "pages": 5
}
```

---

## 🔵 Prediction Endpoints

### Make Prediction
```http
POST /api/predict
Content-Type: application/json

{
  "model_type": "household",
  "features": [1.5, 2.3, 4.2, 5.1, 3.2],
  "user_id": 1,
  "season": "winter"
}
```
**Response** (200):
```json
{
  "success": true,
  "prediction": 2847.35,
  "model_type": "household",
  "type": "prediction",
  "prediction_id": 5
}
```

**Error Response** (400):
```json
{
  "success": false,
  "error": "household model not available"
}
```

### Get Prediction History
```http
GET /api/predictions/1?limit=10
```
**Response** (200):
```json
{
  "success": true,
  "predictions": [
    {
      "id": 5,
      "user_id": 1,
      "prediction_type": "household",
      "season": "winter",
      "input_data": null,
      "predicted_value": 2847.35,
      "confidence_score": null,
      "created_at": "2024-01-15T11:45:00",
      "updated_at": "2024-01-15T11:45:00"
    }
  ],
  "count": 1
}
```

---

## 🔵 Model Information

### List Available Models
```http
GET /api/models
```
**Response** (200):
```json
{
  "available_models": ["household", "industry"],
  "description": "Use model_type in prediction requests"
}
```

### API Info
```http
GET /api/info
```
**Response** (200):
```json
{
  "app_name": "Energy Consumption Forecasting API",
  "version": "1.0.0",
  "endpoints": {
    "users": "/api/users (POST, GET)",
    "predictions": "/api/predict (POST)",
    "history": "/api/predictions/<user_id> (GET)",
    "models": "/api/models (GET)"
  }
}
```

---

## 🔵 Form-based Routes

### Household Prediction (Interactive)
```http
GET /predict/household
```
Returns HTML form for entering household prediction data.

**POST** (submit form):
```
/predict/household
Form Data: features, season (optional), user_id (optional)
```

### Industry Prediction (Interactive)
```http
GET /predict/industry
```
Returns HTML form for entering industry prediction data.

### Seasonal Prediction
```http
GET /predict/seasonal
POST /predict/seasonal
```
Handles seasonal predictions for both household and industry.

---

## 🔵 Health & Info Endpoints

### Health Check
```http
GET /health
```
**Response** (200):
```json
{
  "status": "healthy",
  "timestamp": "192.168.1.1"
}
```

### About
```http
GET /about
```
**Response** (200):
```json
{
  "app_name": "Energy Consumption Forecasting",
  "version": "1.0.0",
  "description": "ML-based energy consumption prediction system"
}
```

### Home
```http
GET /
```
Returns `homepage.html`

---

## 📊 Status Codes

| Code | Meaning |
|------|---------|
| 200 | OK - Request successful |
| 201 | Created - Resource created |
| 400 | Bad Request - Invalid input |
| 404 | Not Found - Resource doesn't exist |
| 500 | Internal Server Error |

---

## ✅ Request Format Requirements

### JSON Endpoints
- **Content-Type**: `application/json`
- **Body**: Valid JSON

### Query Parameters
- `page` (integer): Page number for pagination
- `per_page` (integer): Items per page
- `limit` (integer): Limit results

### Form Data
- Accept both JSON and form-encoded data
- Auto-conversion handled

---

## 🔐 Error Handling

All errors return consistent format:

```json
{
  "error": "Error description",
  "success": false
}
```

Common Errors:
- `"username already exists"` → User creation (400)
- `"email already exists"` → User creation (400)
- `"Invalid email format"` → Email validation (400)
- `"Features must be numeric"` → Feature validation (400)
- `"User not found"` → Get user (404)
- `"Invalid model_type"` → Prediction (400)

---

## 💡 Usage Examples

### Python Requests
```python
import requests

# Create user
user = requests.post('http://localhost:5000/api/users', json={
    'username': 'alice',
    'email': 'alice@example.com'
}).json()

# Make prediction
pred = requests.post('http://localhost:5000/api/predict', json={
    'model_type': 'household',
    'features': [1.5, 2.3, 4.2],
    'user_id': user['user']['id'],
    'season': 'spring'
}).json()

print(f"Predicted: {pred['prediction']}")
```

### JavaScript/Fetch
```javascript
// Create user
const user = await fetch('/api/users', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    username: 'bob',
    email: 'bob@example.com'
  })
}).then(r => r.json());

// Make prediction
const prediction = await fetch('/api/predict', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    model_type: 'industry',
    features: [2.1, 3.4, 5.5],
    user_id: user.user.id
  })
}).then(r => r.json());

console.log(`Predicted: ${prediction.prediction}`);
```

### cURL
```bash
# Create user
curl -X POST http://localhost:5000/api/users \
  -H "Content-Type: application/json" \
  -d '{"username":"charlie","email":"charlie@example.com"}'

# Make prediction
curl -X POST http://localhost:5000/api/predict \
  -H "Content-Type: application/json" \
  -d '{
    "model_type":"household",
    "features":[1.5,2.3,4.2],
    "user_id":1,
    "season":"summer"
  }'

# Get user
curl http://localhost:5000/api/users/1

# List models
curl http://localhost:5000/api/models

# Health check
curl http://localhost:5000/health
```

---

## 📝 Notes

1. User IDs are integers (auto-generated on creation)
2. Features must be numeric (floats or integers)
3. Model types: `household` or `industry`
4. Seasons: `spring`, `summer`, `fall`, `winter` (optional)
5. All timestamps are ISO 8601 format
6. Database is auto-created on first run
7. Models loaded on demand (lazy loading)

---

**API Version**: 1.0.0

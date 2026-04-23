# Smart Guidance and Safety System

A full-stack academic project for career guidance and safety monitoring with AI-powered recommendations.

## Architecture

- **Backend**: Flask API with MongoDB (Python)
- **AI Engine**: Career prediction & safety monitoring (Python/Flask)
- **Frontend**: Interactive web dashboard (Vanilla HTML/CSS/JS)

## Services

| Service | Port | Purpose |
|---------|------|---------|
| Backend | 5000 | Auth, guidance, safety endpoints |
| AI Engine | 8000 | Career predictions & health checks |
| MongoDB | 27017 | Data persistence |

## Setup & Running

### 1. Install Dependencies

```bash
# Backend
cd backend
pip install -r requirements.txt

# AI Engine
cd ../ai_engine
pip install -r requirements.txt
```

### 2. Start Services

**Terminal 1 - AI Engine:**
```bash
cd ai_engine
.venv\Scripts\Activate.ps1
python app.py
# Runs on http://127.0.0.1:8000
```

**Terminal 2 - Backend:**
```bash
cd backend
.venv\Scripts\Activate.ps1
python app.py
# Runs on http://127.0.0.1:5000
```

**Terminal 3 - Frontend:**
Simply open `frontend/public/index.html` in a web browser (no build required)

### 3. Test the System

- Dashboard: http://localhost:3000 (or file system)
- Career Assessment: Enter interests/skills to get recommendations
- Safety Monitor: View system status and alerts

## API Endpoints

### AI Engine (Port 8000)
- `GET /` - Welcome message
- `GET /health` - Health status
- `GET /safety-status` - Safety monitoring status
- `POST /predict` - Career prediction
  ```json
  {
    "interestArea": "Software Engineering",
    "skillSet": ["Python", "APIs"]
  }
  ```

### Backend (Port 5000)
- `GET /` - API documentation
- `POST /auth/register` - User registration
- `POST /auth/login` - User login
- `POST /guidance/career` - Career recommendation (requires JWT)
- `GET /guidance/history` - Get guidance history (requires JWT)
- `GET /safety/status` - Safety status (requires JWT)
- `POST /safety/alert` - Create safety alert (requires JWT)

## Features

✅ User authentication with JWT tokens
✅ AI-powered career path recommendations
✅ Career guidance history tracking
✅ Safety monitoring system
✅ Safety alert management
✅ MongoDB data persistence
✅ Docker support (docker-compose.yml)

## Testing

Test the prediction endpoint:
```python
import requests

response = requests.post('http://127.0.0.1:8000/predict', json={
    'interestArea': 'Software Engineering',
    'skillSet': ['Python', 'APIs', 'Problem Solving']
})
print(response.json())
```

## Project Structure

```
smart-guidance-safety-system/
├── backend/              # Flask backend API
│   ├── app.py           # Main Flask app
│   ├── models.py        # MongoDB models
│   └── requirements.txt
├── ai_engine/           # AI/ML engine
│   ├── app.py          # Flask API wrapper
│   ├── career_model.py # Career predictor
│   ├── safety_monitor.py # Safety logic
│   └── requirements.txt
├── frontend/            # Web interface
│   ├── public/
│   │   └── index.html  # Complete dashboard
│   └── package.json
└── data/
    └── dataset.csv     # Training data
```

## Notes

- MongoDB must be running locally for backend operations
- The system uses in-memory fallbacks if MongoDB is unavailable
- CORS is enabled for frontend-backend communication
- Demo mode works without full authentication setup

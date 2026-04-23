# Quick Start Guide

## Prerequisites
- Python 3.13+
- MongoDB (optional - system has fallbacks)
- Web browser

## Step 1: Install Dependencies

```bash
# Open terminal in project root
cd backend
pip install -r requirements.txt

cd ../ai_engine
pip install -r requirements.txt
```

## Step 2: Start Services

**Terminal 1:**
```bash
cd ai_engine
.venv\Scripts\Activate.ps1
python app.py
```

**Terminal 2:**
```bash
cd backend
.venv\Scripts\Activate.ps1
python app.py
```

## Step 3: Open Frontend

Open `frontend/public/index.html` in your web browser

**OR** Use Python's built-in server:
```bash
cd frontend/public
python -m http.server 3000
```
Then visit: http://localhost:3000

## Step 4: Test the System

```bash
python test_system.py
```

## Features to Try

1. **Dashboard** - View system status
2. **Career Assessment** 
   - Try: Interest = "Data Science", Skills = "Python, Machine Learning, Statistics"
   - Result: Data Scientist recommendation
3. **Safety Monitor** - View monitoring status

## Example Predictions

| Interest Area | Skills | Predicted Career |
|---|---|---|
| Software Engineering | Python, APIs, Algorithms | Software Engineer |
| Data Science | Python, ML, Statistics | Data Scientist |
| Cyber Security | Network Security, Linux | Cybersecurity Analyst |
| Design | UX Research, Figma | UX/UI Designer |

## API Testing with curl

```bash
# Test AI Engine
curl http://127.0.0.1:8000/health

# Test Backend
curl http://127.0.0.1:5000/

# Make a prediction
curl -X POST http://127.0.0.1:8000/predict \
  -H "Content-Type: application/json" \
  -d '{"interestArea":"Software Engineering","skillSet":["Python"]}'
```

## Troubleshooting

**"Connection refused"** 
→ Make sure both services are running

**"ModuleNotFoundError"**
→ Install requirements: `pip install -r requirements.txt`

**"No module named 'pandas'"**
→ Missing AI engine dependencies - reinstall

**MongoDB connection errors**
→ Optional - system works without it, uses in-memory fallbacks


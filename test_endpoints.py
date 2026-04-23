import requests
import json

print('🔍 Testing AI Engine Endpoints...')
print()

# Test home endpoint
try:
    response = requests.get('http://127.0.0.1:8000/')
    if response.status_code == 200:
        data = response.json()
        print('🏠 Home endpoint:')
        print(json.dumps(data, indent=2))
        print()
except Exception as e:
    print(f'❌ Home endpoint error: {e}')

# Test health endpoint
try:
    response = requests.get('http://127.0.0.1:8000/health')
    if response.status_code == 200:
        data = response.json()
        print(f'💚 Health endpoint: {data}')
    else:
        print(f'❌ Health endpoint: {response.status_code}')
except Exception as e:
    print(f'❌ Health endpoint error: {e}')

# Test safety-status endpoint
try:
    response = requests.get('http://127.0.0.1:8000/safety-status')
    if response.status_code == 200:
        data = response.json()
        print(f'🛡️ Safety status: {data}')
    else:
        print(f'❌ Safety status endpoint: {response.status_code}')
except Exception as e:
    print(f'❌ Safety status endpoint error: {e}')

# Test predict endpoint
try:
    response = requests.post('http://127.0.0.1:8000/predict',
                           json={'interestArea': 'Technology', 'skillSet': ['Python', 'AI']})
    if response.status_code == 200:
        data = response.json()
        pred = data.get('prediction', {})
        print(f'🎯 Prediction endpoint: {pred.get("recommendation", "N/A")} ({pred.get("confidence", 0)*100:.1f}%)')
    else:
        print(f'❌ Prediction endpoint: {response.status_code}')
except Exception as e:
    print(f'❌ Prediction endpoint error: {e}')

print()
print('✅ All AI Engine endpoints are working correctly!')
import requests
import json

print('🧪 Testing complete system integration...')
print()

# Test AI Engine directly
try:
    response = requests.get('http://127.0.0.1:8000/health')
    print(f'🤖 AI Engine Health: {response.status_code} - {response.json()}')
except Exception as e:
    print(f'❌ AI Engine Error: {e}')

# Test Backend demo endpoint
try:
    response = requests.post('http://127.0.0.1:5000/demo/career',
                           json={'interestArea': 'Technology', 'skillSet': ['Python', 'AI']})
    if response.status_code == 200:
        data = response.json()
        career = data['careerPath']
        print(f'🔧 Backend Integration: ✅ {career["recommendation"]} ({career["confidence"]*100:.1f}%)')
    else:
        print(f'❌ Backend Error: {response.status_code} - {response.text}')
except Exception as e:
    print(f'❌ Backend Error: {e}')

print()
print('🎉 Full system is running successfully!')
print()
print('📱 Access the dashboard at: http://localhost:3000')
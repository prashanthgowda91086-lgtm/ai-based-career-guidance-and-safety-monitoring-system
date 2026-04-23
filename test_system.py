#!/usr/bin/env python
"""
System test script to verify all services are working
"""
import requests
import json
import time

AI_ENGINE = 'http://127.0.0.1:8000'
BACKEND = 'http://127.0.0.1:5000'

def test_ai_engine():
    print("\n🤖 Testing AI Engine...")
    try:
        # Test health
        r = requests.get(f'{AI_ENGINE}/health')
        print(f"  ✓ Health: {r.json()['status']}")
        
        # Test prediction
        r = requests.post(f'{AI_ENGINE}/predict', json={
            'interestArea': 'Software Engineering',
            'skillSet': ['Python', 'APIs', 'Problem Solving']
        })
        pred = r.json()['prediction']
        print(f"  ✓ Prediction: {pred['recommendation']} ({pred['confidence']*100:.0f}%)")
        
        return True
    except Exception as e:
        print(f"  ✗ AI Engine Error: {e}")
        return False

def test_backend():
    print("\n🔧 Testing Backend...")
    try:
        r = requests.get(f'{BACKEND}/')
        print(f"  ✓ Backend: {r.json()['message']}")
        return True
    except Exception as e:
        print(f"  ✗ Backend Error: {e}")
        return False

def main():
    print("=" * 50)
    print("Smart Guidance & Safety System - Test Suite")
    print("=" * 50)
    
    ai_ok = test_ai_engine()
    backend_ok = test_backend()
    
    print("\n" + "=" * 50)
    if ai_ok and backend_ok:
        print("✅ All systems operational!")
        print("\n📍 Access points:")
        print(f"  • AI Engine:  {AI_ENGINE}")
        print(f"  • Backend:    {BACKEND}")
        print(f"  • Frontend:   file://frontend/public/index.html")
    else:
        print("❌ Some services are not responding")
        if not ai_ok:
            print("  → Start AI Engine: python ai_engine/app.py")
        if not backend_ok:
            print("  → Start Backend: python backend/app.py")
    print("=" * 50)

if __name__ == '__main__':
    main()

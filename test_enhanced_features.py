#!/usr/bin/env python3
"""
Test script to demonstrate all enhanced features are working
"""

import requests
import json

BASE_URL = "http://localhost:5001"

def test_enhanced_features():
    print("🧪 Testing Enhanced Zodiac App Features\n")
    
    # Test 1: Enhanced Aries calculation
    print("1️⃣ Testing Enhanced Aries Features:")
    aries_data = {
        "name": "Aries Test",
        "birth_date": "1990-04-25",
        "birth_time": "10:30",
        "birth_place": "Mumbai, India"
    }
    
    response = requests.post(f"{BASE_URL}/api/calculate", json=aries_data)
    if response.status_code == 200:
        result = response.json()
        personality = result['personality']
        
        print(f"   ✅ Rashi: {result['rashi']['name']}")
        print(f"   ✅ Enhanced Personality Available: {'detailed_personality' in personality}")
        print(f"   ✅ Strengths Available: {'strengths' in personality}")
        print(f"   ✅ Career Profile Available: {'career_profile' in personality}")
        print(f"   ✅ Enhanced Relationships Available: {'enhanced_relationships' in personality}")
        print(f"   ✅ Enhanced Compatibility Available: {'enhanced_compatibility' in personality}")
        
        if 'detailed_personality' in personality and personality['detailed_personality']:
            print(f"   📝 Core Traits: {personality['detailed_personality'].get('core_traits', 'N/A')[:100]}...")
        
        if 'strengths' in personality:
            print(f"   💪 Number of Strengths: {len(personality['strengths'])}")
            
        if 'career_profile' in personality and personality['career_profile']:
            print(f"   💼 Career Paths Available: {len(personality['career_profile'].get('career_paths', {}))}")
    else:
        print(f"   ❌ Error: {response.status_code}")
    
    print("\n" + "="*60 + "\n")
    
    # Test 2: Enhanced Taurus calculation
    print("2️⃣ Testing Enhanced Taurus Features:")
    taurus_data = {
        "name": "Taurus Test",
        "birth_date": "1990-05-15",
        "birth_time": "10:30",
        "birth_place": "Mumbai, India"
    }
    
    response = requests.post(f"{BASE_URL}/api/calculate", json=taurus_data)
    if response.status_code == 200:
        result = response.json()
        print(f"   ✅ Rashi: {result['rashi']['name']}")
        print(f"   ✅ Enhanced Features: {bool(result['personality'].get('detailed_personality'))}")
    else:
        print(f"   ❌ Error: {response.status_code}")
    
    print("\n" + "="*60 + "\n")
    
    # Test 3: Enhanced Gemini calculation
    print("3️⃣ Testing Enhanced Gemini Features:")
    gemini_data = {
        "name": "Gemini Test",
        "birth_date": "1990-06-15",
        "birth_time": "10:30",
        "birth_place": "Mumbai, India"
    }
    
    response = requests.post(f"{BASE_URL}/api/calculate", json=gemini_data)
    if response.status_code == 200:
        result = response.json()
        print(f"   ✅ Rashi: {result['rashi']['name']}")
        print(f"   ✅ Enhanced Features: {bool(result['personality'].get('detailed_personality'))}")
    else:
        print(f"   ❌ Error: {response.status_code}")
    
    print("\n" + "="*60 + "\n")
    
    # Test 4: API Endpoints
    print("4️⃣ Testing Enhanced API Endpoints:")
    
    endpoints = [
        "/api/detailed-personality/0",
        "/api/relationship-compatibility/0", 
        "/api/compare-compatibility/0/4",
        "/api/career-guidance/0",
        "/api/relationship-analysis/0"
    ]
    
    for endpoint in endpoints:
        response = requests.get(f"{BASE_URL}{endpoint}")
        status = "✅" if response.status_code == 200 else "❌"
        print(f"   {status} {endpoint}: {response.status_code}")
    
    print("\n" + "="*60 + "\n")
    print("🎉 Enhanced Features Test Complete!")
    print("\n📱 Access your enhanced zodiac app at:")
    print(f"   🌐 Web Interface: {BASE_URL}")
    print(f"   🔗 Network Access: http://192.168.29.133:5001")

if __name__ == "__main__":
    test_enhanced_features()

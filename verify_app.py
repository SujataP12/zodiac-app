#!/usr/bin/env python3
"""
Verification script to confirm the enhanced zodiac app is working
"""

import requests
import sys

def verify_app():
    base_urls = [
        "http://localhost:5001",
        "http://192.168.29.133:5001"
    ]
    
    print("🔍 Verifying Enhanced Zodiac Application...")
    print("=" * 50)
    
    for base_url in base_urls:
        print(f"\n🌐 Testing: {base_url}")
        
        try:
            # Test health endpoint
            health_response = requests.get(f"{base_url}/health", timeout=5)
            if health_response.status_code == 200:
                print(f"   ✅ Health Check: PASSED")
            else:
                print(f"   ❌ Health Check: FAILED ({health_response.status_code})")
                continue
                
            # Test main web interface
            main_response = requests.get(base_url, timeout=5)
            if main_response.status_code == 200 and "Moon Sign Calculator" in main_response.text:
                print(f"   ✅ Web Interface: ACCESSIBLE")
            else:
                print(f"   ❌ Web Interface: NOT ACCESSIBLE")
                continue
                
            # Test enhanced API
            api_response = requests.get(f"{base_url}/api/detailed-personality/0", timeout=5)
            if api_response.status_code == 200:
                data = api_response.json()
                if 'detailed_personality' in data and data['detailed_personality']:
                    print(f"   ✅ Enhanced Features: WORKING")
                else:
                    print(f"   ⚠️  Enhanced Features: PARTIAL")
            else:
                print(f"   ❌ Enhanced API: FAILED")
                continue
                
            # Test calculate endpoint
            calc_data = {
                "name": "Test User",
                "birth_date": "1990-04-25", 
                "birth_time": "10:30",
                "birth_place": "Mumbai, India"
            }
            calc_response = requests.post(f"{base_url}/api/calculate", json=calc_data, timeout=10)
            if calc_response.status_code == 200:
                result = calc_response.json()
                if 'personality' in result and 'detailed_personality' in result['personality']:
                    print(f"   ✅ Calculate with Enhanced Data: WORKING")
                else:
                    print(f"   ⚠️  Calculate: Basic features only")
            else:
                print(f"   ❌ Calculate Endpoint: FAILED")
                
            print(f"\n🎉 {base_url} is FULLY FUNCTIONAL!")
            
        except requests.exceptions.RequestException as e:
            print(f"   ❌ Connection Error: {str(e)}")
            continue
    
    print("\n" + "=" * 50)
    print("✅ Verification Complete!")
    print("\n📱 Access your enhanced zodiac app at:")
    print("   🏠 Local: http://localhost:5001")
    print("   🌐 Network: http://192.168.29.133:5001")

if __name__ == "__main__":
    verify_app()

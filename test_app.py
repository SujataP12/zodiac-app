"""
Test script for Moon Sign Calculator
Run this to verify the application works correctly
"""

from moon_calculator import MoonSignCalculator
from personality_traits import PersonalityTraits
import json

def test_moon_calculator():
    """Test the moon sign calculation functionality"""
    print("🌙 Testing Moon Sign Calculator...")
    
    try:
        calculator = MoonSignCalculator()
        
        # Test calculation with sample data
        result = calculator.calculate_moon_sign(
            birth_date="1990-05-15",
            birth_time="14:30",
            birth_place="Mumbai, India",
            name="Test User"
        )
        
        print("✅ Moon Sign Calculation Successful!")
        print(f"   Name: {result['name']}")
        print(f"   Rashi: {result['rashi']['name']}")
        print(f"   Nakshatra: {result['nakshatra']['name']} (Pada {result['nakshatra']['pada']})")
        print(f"   Moon Position: {result['moon_position']['longitude']:.2f}°")
        
        return True
        
    except Exception as e:
        print(f"❌ Moon Sign Calculation Failed: {e}")
        return False

def test_personality_traits():
    """Test the personality traits functionality"""
    print("\n🎭 Testing Personality Traits...")
    
    try:
        traits = PersonalityTraits()
        
        # Test getting personality profile
        profile = traits.get_personality_profile(0)  # Aries
        
        if profile:
            print("✅ Personality Traits Successful!")
            print(f"   Rashi: {profile['name']}")
            print(f"   Element: {profile['element']}")
            print(f"   Ruling Planet: {profile['ruling_planet']}")
            print(f"   Positive Traits: {len(profile['positive_traits'])} traits")
            print(f"   Career Options: {len(profile['career_inclinations'])} options")
            
            return True
        else:
            print("❌ No personality profile found")
            return False
            
    except Exception as e:
        print(f"❌ Personality Traits Failed: {e}")
        return False

def test_all_rashis():
    """Test all 12 rashis for completeness"""
    print("\n🔄 Testing All Rashis...")
    
    try:
        traits = PersonalityTraits()
        rashi_names = [
            "Mesha (Aries)", "Vrishabha (Taurus)", "Mithuna (Gemini)",
            "Karka (Cancer)", "Simha (Leo)", "Kanya (Virgo)",
            "Tula (Libra)", "Vrishchika (Scorpio)", "Dhanu (Sagittarius)",
            "Makara (Capricorn)", "Kumbha (Aquarius)", "Meena (Pisces)"
        ]
        
        missing_rashis = []
        
        for i in range(12):
            profile = traits.get_personality_profile(i)
            if not profile:
                missing_rashis.append(rashi_names[i])
        
        if not missing_rashis:
            print("✅ All 12 Rashis Available!")
            print("   Complete zodiac database loaded successfully")
            return True
        else:
            print(f"❌ Missing Rashis: {', '.join(missing_rashis)}")
            return False
            
    except Exception as e:
        print(f"❌ Rashi Test Failed: {e}")
        return False

def main():
    """Run all tests"""
    print("🚀 Starting Moon Sign Calculator Tests...\n")
    
    tests_passed = 0
    total_tests = 3
    
    # Run individual tests
    if test_moon_calculator():
        tests_passed += 1
    
    if test_personality_traits():
        tests_passed += 1
    
    if test_all_rashis():
        tests_passed += 1
    
    # Summary
    print(f"\n📊 Test Results: {tests_passed}/{total_tests} tests passed")
    
    if tests_passed == total_tests:
        print("🎉 All tests passed! Your zodiac application is ready to use.")
        print("\n🌐 To start the web application, run:")
        print("   python app.py")
        print("\n   Then open http://localhost:5000 in your browser")
    else:
        print("⚠️  Some tests failed. Please check the error messages above.")
        print("   Make sure all required packages are installed:")
        print("   pip install -r requirements.txt")

if __name__ == "__main__":
    main()

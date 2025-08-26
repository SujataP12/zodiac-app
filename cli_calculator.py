#!/usr/bin/env python3
"""
Command Line Interface for Moon Sign Calculator
Quick way to calculate zodiac signs without web interface
"""

from moon_calculator import MoonSignCalculator
from personality_traits import PersonalityTraits
import sys
from datetime import datetime

def get_user_input():
    """Get birth details from user input"""
    print("🌙 Welcome to Moon Sign Calculator")
    print("=" * 40)
    
    try:
        name = input("Enter your name: ").strip()
        if not name:
            raise ValueError("Name cannot be empty")
        
        birth_date = input("Enter birth date (YYYY-MM-DD): ").strip()
        # Validate date format
        datetime.strptime(birth_date, "%Y-%m-%d")
        
        birth_time = input("Enter birth time (HH:MM): ").strip()
        # Validate time format
        datetime.strptime(birth_time, "%H:%M")
        
        birth_place = input("Enter birth place (City, State, Country): ").strip()
        if not birth_place:
            raise ValueError("Birth place cannot be empty")
        
        return {
            'name': name,
            'birth_date': birth_date,
            'birth_time': birth_time,
            'birth_place': birth_place
        }
        
    except ValueError as e:
        print(f"❌ Invalid input: {e}")
        return None
    except KeyboardInterrupt:
        print("\n👋 Goodbye!")
        sys.exit(0)

def display_results(result):
    """Display calculation results in a formatted way"""
    print("\n" + "=" * 50)
    print("🌙 YOUR ZODIAC PROFILE")
    print("=" * 50)
    
    # Basic Information
    print(f"👤 Name: {result['name']}")
    print(f"📅 Birth: {result['birth_details']['date']} at {result['birth_details']['time']}")
    print(f"📍 Place: {result['birth_details']['place']}")
    
    # Moon Sign Information
    print(f"\n🌙 Moon Sign: {result['rashi']['name']}")
    print(f"⭐ Nakshatra: {result['nakshatra']['name']} (Pada {result['nakshatra']['pada']})")
    print(f"🌐 Moon Position: {result['moon_position']['longitude']:.2f}° longitude")
    
    # Get personality traits
    traits = PersonalityTraits()
    personality = traits.get_personality_profile(result['rashi']['index'])
    
    if personality:
        print(f"\n🎭 PERSONALITY OVERVIEW")
        print("-" * 30)
        print(f"Element: {personality['element']}")
        print(f"Ruling Planet: {personality['ruling_planet']}")
        print(f"Symbol: {personality['symbol']}")
        print(f"\n{personality['personality_overview']}")
        
        print(f"\n✨ TOP POSITIVE TRAITS:")
        for i, trait in enumerate(personality['positive_traits'][:5], 1):
            print(f"   {i}. {trait}")
        
        print(f"\n💼 CAREER INCLINATIONS:")
        for i, career in enumerate(personality['career_inclinations'][:5], 1):
            print(f"   {i}. {career}")
        
        print(f"\n🍀 LUCKY ELEMENTS:")
        print(f"   Colors: {', '.join(personality['lucky_elements']['colors'])}")
        print(f"   Numbers: {', '.join(map(str, personality['lucky_elements']['numbers']))}")
        print(f"   Days: {', '.join(personality['lucky_elements']['days'])}")
        print(f"   Gemstones: {', '.join(personality['lucky_elements']['gemstones'])}")

def main():
    """Main CLI application"""
    try:
        # Get user input
        user_data = get_user_input()
        if not user_data:
            return
        
        print("\n🔄 Calculating your moon sign...")
        print("   (This may take a moment for first-time setup)")
        
        # Initialize calculator
        calculator = MoonSignCalculator()
        
        # Calculate moon sign
        result = calculator.calculate_moon_sign(
            birth_date=user_data['birth_date'],
            birth_time=user_data['birth_time'],
            birth_place=user_data['birth_place'],
            name=user_data['name']
        )
        
        # Display results
        display_results(result)
        
        print(f"\n🌐 For detailed analysis, visit the web interface:")
        print(f"   Run: python app.py")
        print(f"   Then open: http://localhost:5000")
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("Please check your input and try again.")
        
        # Provide helpful hints
        if "location" in str(e).lower() or "not found" in str(e).lower():
            print("\n💡 Tip: Try different location formats:")
            print("   - Mumbai, India")
            print("   - New York, NY, USA")
            print("   - London, UK")
        
        if "ephemeris" in str(e).lower() or "skyfield" in str(e).lower():
            print("\n💡 Tip: First run may take time to download astronomical data")

if __name__ == "__main__":
    main()

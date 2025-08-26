#!/usr/bin/env python3
"""
Setup script for Moon Sign Calculator
Handles installation and initial setup
"""

import subprocess
import sys
import os
from pathlib import Path

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required")
        print(f"   Current version: {sys.version}")
        return False
    
    print(f"✅ Python version: {sys.version.split()[0]}")
    return True

def install_requirements():
    """Install required packages"""
    print("\n📦 Installing required packages...")
    
    try:
        subprocess.check_call([
            sys.executable, "-m", "pip", "install", "-r", "requirements.txt"
        ])
        print("✅ All packages installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install packages: {e}")
        return False

def create_directories():
    """Create necessary directories"""
    print("\n📁 Creating directories...")
    
    directories = ["templates", "static", "data"]
    
    for directory in directories:
        Path(directory).mkdir(exist_ok=True)
    
    print("✅ Directories created!")
    return True

def download_ephemeris_data():
    """Pre-download ephemeris data"""
    print("\n🌌 Downloading astronomical data...")
    print("   (This may take a few minutes on first setup)")
    
    try:
        from skyfield.api import load
        
        # This will download the ephemeris file if not present
        eph = load('de421.bsp')
        print("✅ Astronomical data downloaded!")
        return True
        
    except Exception as e:
        print(f"⚠️  Could not pre-download data: {e}")
        print("   Data will be downloaded on first use")
        return True  # Not critical for setup

def test_installation():
    """Test if everything is working"""
    print("\n🧪 Testing installation...")
    
    try:
        # Test imports
        from moon_calculator import MoonSignCalculator
        from personality_traits import PersonalityTraits
        
        # Quick functionality test
        traits = PersonalityTraits()
        profile = traits.get_personality_profile(0)
        
        if profile and profile['name'] == "Mesha (Aries)":
            print("✅ Installation test passed!")
            return True
        else:
            print("❌ Installation test failed - personality data issue")
            return False
            
    except ImportError as e:
        print(f"❌ Installation test failed - import error: {e}")
        return False
    except Exception as e:
        print(f"❌ Installation test failed: {e}")
        return False

def display_usage_instructions():
    """Show how to use the application"""
    print("\n" + "=" * 50)
    print("🎉 SETUP COMPLETE!")
    print("=" * 50)
    
    print("\n🚀 How to use your Moon Sign Calculator:")
    print("\n1. Web Interface (Recommended):")
    print("   python app.py")
    print("   Then open: http://localhost:5000")
    
    print("\n2. Command Line Interface:")
    print("   python cli_calculator.py")
    
    print("\n3. Run Tests:")
    print("   python test_app.py")
    
    print("\n📚 Features:")
    print("   ✓ Accurate astronomical calculations")
    print("   ✓ 12 Vedic Rashis (Moon Signs)")
    print("   ✓ 27 Nakshatras with Padas")
    print("   ✓ Detailed personality analysis")
    print("   ✓ Career guidance")
    print("   ✓ Lucky elements")
    print("   ✓ Compatibility information")
    
    print("\n🌟 Example Birth Details to Try:")
    print("   Name: Priya Sharma")
    print("   Date: 1995-08-20")
    print("   Time: 09:15")
    print("   Place: Delhi, India")

def main():
    """Main setup function"""
    print("🌙 Moon Sign Calculator - Setup")
    print("=" * 40)
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Install requirements
    if not install_requirements():
        print("\n💡 Try installing manually:")
        print("   pip install skyfield pytz geopy flask flask-cors python-dateutil requests")
        sys.exit(1)
    
    # Create directories
    if not create_directories():
        sys.exit(1)
    
    # Download ephemeris data
    download_ephemeris_data()
    
    # Test installation
    if not test_installation():
        print("\n⚠️  Setup completed with warnings.")
        print("   Try running: python test_app.py")
    else:
        display_usage_instructions()

if __name__ == "__main__":
    main()

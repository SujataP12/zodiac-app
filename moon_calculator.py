"""
Moon Sign Calculator using Skyfield for accurate astronomical calculations
Based on Vedic astrology system with real-time ephemeris data
"""

from skyfield.api import load, Topos
from skyfield.almanac import find_discrete, risings_and_settings
from datetime import datetime, timezone
import pytz
from geopy.geocoders import Nominatim
import math

class MoonSignCalculator:
    def __init__(self):
        # Load ephemeris data
        self.ts = load.timescale()
        self.eph = load('de421.bsp')  # JPL ephemeris
        self.earth = self.eph['earth']
        self.moon = self.eph['moon']
        
        # Vedic Rashi boundaries (sidereal zodiac)
        # Ayanamsa (precession correction) - using Lahiri ayanamsa
        self.ayanamsa_base = 23.85  # degrees for 2000 CE
        
        # Rashi names in order
        self.rashis = [
            "Mesha (Aries)", "Vrishabha (Taurus)", "Mithuna (Gemini)",
            "Karka (Cancer)", "Simha (Leo)", "Kanya (Virgo)",
            "Tula (Libra)", "Vrishchika (Scorpio)", "Dhanu (Sagittarius)",
            "Makara (Capricorn)", "Kumbha (Aquarius)", "Meena (Pisces)"
        ]
        
        # Nakshatra names (27 lunar mansions)
        self.nakshatras = [
            "Ashwini", "Bharani", "Krittika", "Rohini", "Mrigashira",
            "Ardra", "Punarvasu", "Pushya", "Ashlesha", "Magha",
            "Purva Phalguni", "Uttara Phalguni", "Hasta", "Chitra", "Swati",
            "Vishakha", "Anuradha", "Jyeshtha", "Mula", "Purva Ashadha",
            "Uttara Ashadha", "Shravana", "Dhanishta", "Shatabhisha",
            "Purva Bhadrapada", "Uttara Bhadrapada", "Revati"
        ]

    def get_coordinates(self, location_name):
        """Get latitude and longitude for a location"""
        try:
            geolocator = Nominatim(user_agent="moon_sign_calculator")
            location = geolocator.geocode(location_name)
            if location:
                return location.latitude, location.longitude
            else:
                raise ValueError(f"Location '{location_name}' not found")
        except Exception as e:
            raise ValueError(f"Error finding location: {str(e)}")

    def calculate_ayanamsa(self, year):
        """Calculate Lahiri Ayanamsa for given year"""
        # Simplified calculation - in production, use more precise formulas
        years_from_2000 = year - 2000
        ayanamsa = self.ayanamsa_base + (years_from_2000 * 0.0139)  # ~50.3 arcsec/year
        return ayanamsa

    def get_moon_position(self, birth_datetime, latitude, longitude):
        """Calculate Moon's position at birth time and location"""
        try:
            # Create location object
            location = self.earth + Topos(latitude_degrees=latitude, 
                                        longitude_degrees=longitude)
            
            # Convert datetime to Skyfield time
            if birth_datetime.tzinfo is None:
                # Assume local time, convert to UTC
                birth_datetime = birth_datetime.replace(tzinfo=timezone.utc)
            
            t = self.ts.from_datetime(birth_datetime)
            
            # Get Moon's position relative to Earth
            astrometric = location.at(t).observe(self.moon)
            apparent = astrometric.apparent()
            
            # Get ecliptic coordinates
            lat, lon, distance = apparent.ecliptic_latlon()
            
            # Convert to degrees
            moon_longitude = lon.degrees
            
            # Apply ayanamsa correction for sidereal zodiac
            ayanamsa = self.calculate_ayanamsa(birth_datetime.year)
            sidereal_longitude = (moon_longitude - ayanamsa) % 360
            
            return sidereal_longitude, lat.degrees
            
        except Exception as e:
            raise ValueError(f"Error calculating moon position: {str(e)}")

    def get_rashi(self, moon_longitude):
        """Determine Rashi (zodiac sign) from Moon's longitude"""
        # Each rashi spans 30 degrees
        rashi_index = int(moon_longitude // 30)
        return self.rashis[rashi_index], rashi_index

    def get_nakshatra(self, moon_longitude):
        """Determine Nakshatra from Moon's longitude"""
        # Each nakshatra spans 13.333... degrees (360/27)
        nakshatra_span = 360 / 27
        nakshatra_index = int(moon_longitude // nakshatra_span)
        
        # Calculate pada (quarter within nakshatra)
        pada_span = nakshatra_span / 4
        pada = int((moon_longitude % nakshatra_span) // pada_span) + 1
        
        return self.nakshatras[nakshatra_index], nakshatra_index, pada

    def calculate_moon_sign(self, birth_date, birth_time, birth_place, name):
        """Main function to calculate complete moon sign details"""
        try:
            # Parse birth date and time
            if isinstance(birth_date, str):
                birth_date = datetime.strptime(birth_date, "%Y-%m-%d").date()
            
            if isinstance(birth_time, str):
                birth_time = datetime.strptime(birth_time, "%H:%M").time()
            
            # Combine date and time
            birth_datetime = datetime.combine(birth_date, birth_time)
            
            # Get coordinates for birth place
            latitude, longitude = self.get_coordinates(birth_place)
            
            # Calculate Moon's position
            moon_longitude, moon_latitude = self.get_moon_position(
                birth_datetime, latitude, longitude
            )
            
            # Get Rashi and Nakshatra
            rashi_name, rashi_index = self.get_rashi(moon_longitude)
            nakshatra_name, nakshatra_index, pada = self.get_nakshatra(moon_longitude)
            
            return {
                'name': name,
                'birth_details': {
                    'date': birth_date.strftime("%Y-%m-%d"),
                    'time': birth_time.strftime("%H:%M"),
                    'place': birth_place,
                    'coordinates': {'latitude': latitude, 'longitude': longitude}
                },
                'moon_position': {
                    'longitude': round(moon_longitude, 4),
                    'latitude': round(moon_latitude, 4)
                },
                'rashi': {
                    'name': rashi_name,
                    'index': rashi_index
                },
                'nakshatra': {
                    'name': nakshatra_name,
                    'index': nakshatra_index,
                    'pada': pada
                }
            }
            
        except Exception as e:
            raise ValueError(f"Error in calculation: {str(e)}")

# Example usage
if __name__ == "__main__":
    calculator = MoonSignCalculator()
    
    # Test calculation
    try:
        result = calculator.calculate_moon_sign(
            birth_date="1990-05-15",
            birth_time="14:30",
            birth_place="Mumbai, India",
            name="Test User"
        )
        
        print("Moon Sign Calculation Result:")
        print(f"Name: {result['name']}")
        print(f"Rashi: {result['rashi']['name']}")
        print(f"Nakshatra: {result['nakshatra']['name']} (Pada {result['nakshatra']['pada']})")
        print(f"Moon Position: {result['moon_position']['longitude']:.2f}°")
        
    except Exception as e:
        print(f"Error: {e}")

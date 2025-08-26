# Moon Sign Calculator - Vedic Astrology App

A modern, astronomically accurate Moon Sign Calculator based on real-time ephemeris data and Vedic astrology principles. This application calculates your Rashi (Moon Sign) and Nakshatra using the Skyfield astronomy library with precise astronomical calculations.

## Features

### 🌙 Accurate Astronomical Calculations
- Uses Skyfield library with JPL ephemeris data (DE421)
- Real-time Moon position calculations
- Lahiri Ayanamsa correction for sidereal zodiac
- Location-based calculations with precise coordinates

### 🎯 Comprehensive Zodiac Analysis
- **Rashi (Moon Sign)**: 12 Vedic zodiac signs
- **Nakshatra**: 27 lunar mansions with Pada calculations
- **Personality Traits**: Detailed characteristics for each sign
- **Career Inclinations**: Professional guidance based on zodiac
- **Compatibility**: Relationship compatibility analysis
- **Lucky Elements**: Colors, numbers, days, and gemstones

### 🌐 Modern Web Interface
- Clean, responsive design
- Real-time calculations
- Mobile-friendly interface
- REST API for integrations

## Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Setup Instructions

1. **Clone or create the project directory:**
```bash
mkdir zodiac_app
cd zodiac_app
```

2. **Install required packages:**
```bash
pip install -r requirements.txt
```

3. **Download ephemeris data (first run):**
The Skyfield library will automatically download the required ephemeris files on first use.

4. **Run the application:**
```bash
python app.py
```

5. **Access the application:**
Open your browser and go to `http://localhost:5000`

## Project Structure

```
zodiac_app/
├── app.py                 # Flask web application
├── moon_calculator.py     # Core astronomical calculations
├── personality_traits.py  # Zodiac personality database
├── requirements.txt       # Python dependencies
├── templates/
│   └── index.html        # Web interface
└── README.md             # This file
```

## API Endpoints

### Calculate Moon Sign
```http
POST /api/calculate
Content-Type: application/json

{
    "name": "John Doe",
    "birth_date": "1990-05-15",
    "birth_time": "14:30",
    "birth_place": "Mumbai, India"
}
```

### Get Personality Profile
```http
GET /api/personality/{rashi_index}
```

### Get Compatibility Information
```http
GET /api/compatibility/{rashi_index}
```

### List All Rashis
```http
GET /api/rashis
```

## Usage Examples

### Web Interface
1. Open the application in your browser
2. Enter your birth details:
   - Name (the name that wakes you up from sleep)
   - Birth date
   - Birth time
   - Birth place (city, state, country)
3. Click "Calculate My Moon Sign"
4. View your complete zodiac profile

### API Usage (Python)
```python
import requests

# Calculate moon sign
data = {
    "name": "Priya Sharma",
    "birth_date": "1995-08-20",
    "birth_time": "09:15",
    "birth_place": "Delhi, India"
}

response = requests.post('http://localhost:5000/api/calculate', json=data)
result = response.json()

print(f"Moon Sign: {result['rashi']['name']}")
print(f"Nakshatra: {result['nakshatra']['name']}")
```

## Technical Details

### Astronomical Accuracy
- **Ephemeris Data**: JPL DE421 (high precision planetary positions)
- **Ayanamsa**: Lahiri Ayanamsa for sidereal zodiac conversion
- **Coordinate System**: Ecliptic longitude for zodiac calculations
- **Location Precision**: Geocoding with latitude/longitude accuracy

### Zodiac System
- **12 Rashis**: Traditional Vedic zodiac signs
- **27 Nakshatras**: Lunar mansions with 4 Padas each
- **Sidereal Zodiac**: Astronomically accurate, not tropical
- **Cultural Authenticity**: Based on traditional Vedic principles

## Customization

### Adding New Personality Traits
Edit `personality_traits.py` to add or modify zodiac characteristics:

```python
# Add new traits to existing rashis
self.rashi_traits[0]["new_category"] = ["trait1", "trait2"]

# Modify existing traits
self.rashi_traits[0]["positive_traits"].append("New positive trait")
```

### Extending API Functionality
Add new endpoints in `app.py`:

```python
@app.route('/api/daily-horoscope/<int:rashi_index>')
def daily_horoscope(rashi_index):
    # Implementation for daily predictions
    pass
```

## Future Enhancements

### Planned Features
- **Daily Panchang**: Hindu calendar calculations
- **Horoscope Generation**: Detailed birth chart analysis
- **Dasha Calculations**: Planetary periods
- **Transit Analysis**: Current planetary influences
- **Muhurat Finder**: Auspicious timing calculations
- **Compatibility Matching**: Detailed relationship analysis

### Integration Possibilities
- **Temple Software**: Integration with religious institutions
- **Astrology Platforms**: API for astrology websites
- **Mobile Apps**: React Native or Flutter frontend
- **WhatsApp Bot**: Automated zodiac calculations
- **Voice Assistants**: Alexa/Google Assistant integration

## Contributing

### Development Setup
1. Fork the repository
2. Create a virtual environment
3. Install dependencies
4. Make your changes
5. Test thoroughly
6. Submit a pull request

### Code Standards
- Follow PEP 8 for Python code
- Add docstrings for all functions
- Include error handling
- Write unit tests for new features

## License

This project is open source and available under the MIT License.

## Support

For questions, issues, or feature requests:
- Create an issue on the repository
- Contact the development team
- Check the documentation

## Acknowledgments

- **Skyfield Library**: For astronomical calculations
- **Vedic Astrology**: Traditional knowledge system
- **JPL Ephemeris**: NASA's precise planetary data
- **Flask Framework**: Web application framework

---

**Note**: This application is for educational and entertainment purposes. While astronomically accurate, astrological interpretations are based on traditional beliefs and should not be used as the sole basis for important life decisions.

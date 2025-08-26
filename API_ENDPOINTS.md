# Enhanced Zodiac App - API Endpoints

## Application Access Links

### Main Web Interface
- **Local Access**: http://localhost:5001
- **Network Access**: http://192.168.29.133:5001

## API Endpoints

### Basic Endpoints
- `GET /health` - Health check
- `POST /api/calculate` - Calculate moon sign with birth details
- `GET /api/rashis` - List all zodiac signs
- `GET /api/personality/<rashi_index>` - Basic personality traits

### Enhanced Endpoints (NEW)

#### Detailed Personality Analysis
- `GET /api/detailed-personality/<rashi_index>` - Complete personality analysis
  - Example: http://localhost:5001/api/detailed-personality/0 (Aries)

#### Relationship & Compatibility
- `GET /api/relationship-compatibility/<rashi_index>` - Love and friendship compatibility
  - Example: http://localhost:5001/api/relationship-compatibility/0

- `GET /api/compare-compatibility/<rashi1>/<rashi2>` - Compare two signs
  - Example: http://localhost:5001/api/compare-compatibility/0/4 (Aries vs Leo)

- `GET /api/relationship-analysis/<rashi_index>` - Family, friendship, romantic analysis
  - Example: http://localhost:5001/api/relationship-analysis/0

#### Career Guidance
- `GET /api/career-guidance/<rashi_index>` - Detailed career recommendations
  - Example: http://localhost:5001/api/career-guidance/0

## Rashi Index Reference
- 0: Mesha (Aries)
- 1: Vrishabha (Taurus)  
- 2: Mithuna (Gemini)
- 3: Karka (Cancer)
- 4: Simha (Leo)
- 5: Kanya (Virgo)
- 6: Tula (Libra)
- 7: Vrishchika (Scorpio)
- 8: Dhanu (Sagittarius)
- 9: Makara (Capricorn)
- 10: Kumbha (Aquarius)
- 11: Meena (Pisces)

## Quick Test Commands

```bash
# Test detailed personality for Aries
curl http://localhost:5001/api/detailed-personality/0

# Test compatibility between Aries and Leo
curl http://localhost:5001/api/compare-compatibility/0/4

# Test career guidance for Leo
curl http://localhost:5001/api/career-guidance/4

# Test relationship analysis for Taurus
curl http://localhost:5001/api/relationship-analysis/1
```

## Application Status: ✅ RUNNING
- Process ID: 1201168
- Port: 5001
- Status: Healthy
- All enhanced features active

"""
Flask Web Application for Moon Sign Calculator
Provides REST API and web interface for zodiac calculations
"""

from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from moon_calculator import MoonSignCalculator
from personality_traits import PersonalityTraits
import json
from datetime import datetime

app = Flask(__name__)
CORS(app)

# Initialize calculators
moon_calc = MoonSignCalculator()
personality = PersonalityTraits()

@app.route('/')
def index():
    """Main page with form for zodiac calculation"""
    return render_template('index.html')

@app.route('/api/calculate', methods=['POST'])
def calculate_zodiac():
    """API endpoint to calculate moon sign and personality"""
    try:
        data = request.get_json()
        
        # Validate required fields
        required_fields = ['name', 'birth_date', 'birth_time', 'birth_place']
        for field in required_fields:
            if field not in data or not data[field]:
                return jsonify({'error': f'Missing required field: {field}'}), 400
        
        # Calculate moon sign
        result = moon_calc.calculate_moon_sign(
            birth_date=data['birth_date'],
            birth_time=data['birth_time'],
            birth_place=data['birth_place'],
            name=data['name']
        )
        
        # Get personality traits
        rashi_index = result['rashi']['index']
        personality_profile = personality.get_personality_profile(rashi_index)
        compatibility = personality.get_compatibility_overview(rashi_index)
        
        # Get enhanced personality data
        enhanced_personality = {
            **personality_profile,
            'detailed_personality': personality_profile.get('detailed_personality', {}),
            'strengths': personality_profile.get('strengths', personality_profile.get('positive_traits', [])),
            'weaknesses': personality_profile.get('weaknesses', personality_profile.get('negative_traits', [])),
            'career_profile': personality_profile.get('career_profile', {}),
            'enhanced_relationships': personality_profile.get('relationships', {}),
            'enhanced_compatibility': personality_profile.get('compatibility', {})
        }
        
        # Combine results
        complete_result = {
            **result,
            'personality': enhanced_personality,
            'compatibility': compatibility,
            'calculation_timestamp': datetime.now().isoformat()
        }
        
        return jsonify(complete_result)
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/personality/<int:rashi_index>')
def get_personality(rashi_index):
    """Get personality traits for a specific rashi"""
    try:
        if rashi_index < 0 or rashi_index > 11:
            return jsonify({'error': 'Invalid rashi index. Must be between 0-11'}), 400
        
        profile = personality.get_personality_profile(rashi_index)
        if profile:
            return jsonify(profile)
        else:
            return jsonify({'error': 'Personality profile not found'}), 404
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/compatibility/<int:rashi_index>')
def get_compatibility(rashi_index):
    """Get compatibility information for a specific rashi"""
    try:
        if rashi_index < 0 or rashi_index > 11:
            return jsonify({'error': 'Invalid rashi index. Must be between 0-11'}), 400
        
        compatibility = personality.get_compatibility_overview(rashi_index)
        if compatibility:
            # Convert indices to rashi names
            rashi_names = [
                "Mesha (Aries)", "Vrishabha (Taurus)", "Mithuna (Gemini)",
                "Karka (Cancer)", "Simha (Leo)", "Kanya (Virgo)",
                "Tula (Libra)", "Vrishchika (Scorpio)", "Dhanu (Sagittarius)",
                "Makara (Capricorn)", "Kumbha (Aquarius)", "Meena (Pisces)"
            ]
            
            result = {
                'best_matches': [rashi_names[i] for i in compatibility['best']],
                'good_matches': [rashi_names[i] for i in compatibility['good']],
                'challenging_matches': [rashi_names[i] for i in compatibility['challenging']]
            }
            return jsonify(result)
        else:
            return jsonify({'error': 'Compatibility information not found'}), 404
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/rashis')
def list_rashis():
    """List all rashis with basic information"""
    rashis = []
    for i in range(12):
        profile = personality.get_personality_profile(i)
        if profile:
            rashis.append({
                'index': i,
                'name': profile['name'],
                'element': profile['element'],
                'ruling_planet': profile['ruling_planet'],
                'symbol': profile['symbol']
            })
    
    return jsonify(rashis)

@app.route('/api/detailed-personality/<int:rashi_index>')
def get_detailed_personality(rashi_index):
    """Get detailed personality analysis for a specific rashi"""
    try:
        if rashi_index < 0 or rashi_index > 11:
            return jsonify({'error': 'Invalid rashi index. Must be between 0-11'}), 400
        
        profile = personality.get_personality_profile(rashi_index)
        if profile:
            # Extract detailed personality information
            detailed_info = {
                'basic_info': {
                    'name': profile['name'],
                    'element': profile['element'],
                    'ruling_planet': profile['ruling_planet'],
                    'symbol': profile['symbol'],
                    'overview': profile['personality_overview']
                },
                'detailed_personality': profile.get('detailed_personality', {}),
                'strengths': profile.get('strengths', profile.get('positive_traits', [])),
                'weaknesses': profile.get('weaknesses', profile.get('negative_traits', [])),
                'career_profile': profile.get('career_profile', {
                    'career_inclinations': profile.get('career_inclinations', [])
                }),
                'relationships': profile.get('relationships', {}),
                'health_tendencies': profile.get('health_tendencies', []),
                'lucky_elements': profile.get('lucky_elements', {})
            }
            return jsonify(detailed_info)
        else:
            return jsonify({'error': 'Personality profile not found'}), 404
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/relationship-compatibility/<int:rashi_index>')
def get_relationship_compatibility(rashi_index):
    """Get detailed relationship compatibility for a specific rashi"""
    try:
        if rashi_index < 0 or rashi_index > 11:
            return jsonify({'error': 'Invalid rashi index. Must be between 0-11'}), 400
        
        profile = personality.get_personality_profile(rashi_index)
        if profile and 'compatibility' in profile:
            return jsonify({
                'rashi_name': profile['name'],
                'love_compatibility': profile['compatibility']['love_matches'],
                'friendship_compatibility': profile['compatibility']['friendship_matches']
            })
        else:
            return jsonify({'error': 'Compatibility information not found'}), 404
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/compare-compatibility/<int:rashi1>/<int:rashi2>')
def compare_compatibility(rashi1, rashi2):
    """Compare compatibility between two rashis"""
    try:
        if rashi1 < 0 or rashi1 > 11 or rashi2 < 0 or rashi2 > 11:
            return jsonify({'error': 'Invalid rashi indices. Must be between 0-11'}), 400
        
        compatibility_analysis = personality.get_detailed_compatibility(rashi1, rashi2)
        if compatibility_analysis:
            return jsonify(compatibility_analysis)
        else:
            return jsonify({'error': 'Compatibility analysis not available'}), 404
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/career-guidance/<int:rashi_index>')
def get_career_guidance(rashi_index):
    """Get detailed career guidance for a specific rashi"""
    try:
        if rashi_index < 0 or rashi_index > 11:
            return jsonify({'error': 'Invalid rashi index. Must be between 0-11'}), 400
        
        profile = personality.get_personality_profile(rashi_index)
        if profile:
            career_info = {
                'rashi_name': profile['name'],
                'career_profile': profile.get('career_profile', {}),
                'career_inclinations': profile.get('career_inclinations', []),
                'strengths_for_career': profile.get('strengths', profile.get('positive_traits', [])),
                'areas_to_develop': profile.get('weaknesses', profile.get('negative_traits', []))
            }
            return jsonify(career_info)
        else:
            return jsonify({'error': 'Career guidance not found'}), 404
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/relationship-analysis/<int:rashi_index>')
def get_relationship_analysis(rashi_index):
    """Get detailed relationship analysis for a specific rashi"""
    try:
        if rashi_index < 0 or rashi_index > 11:
            return jsonify({'error': 'Invalid rashi index. Must be between 0-11'}), 400
        
        profile = personality.get_personality_profile(rashi_index)
        if profile:
            relationship_info = {
                'rashi_name': profile['name'],
                'family_relationships': profile.get('relationships', {}).get('with_family', {}),
                'friendships': profile.get('relationships', {}).get('with_friends', {}),
                'romantic_relationships': profile.get('relationships', {}).get('romantic_relationships', {}),
                'general_relationship_traits': profile.get('relationships', {})
            }
            return jsonify(relationship_info)
        else:
            return jsonify({'error': 'Relationship analysis not found'}), 404
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/health')
def health_check():
    """Health check endpoint"""
    return jsonify({'status': 'healthy', 'timestamp': datetime.now().isoformat()})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5001)

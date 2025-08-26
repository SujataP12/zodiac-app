#!/usr/bin/env python3
"""
Script to enhance the remaining zodiac signs with detailed personality information
"""

# Enhanced data for remaining signs
remaining_signs_data = {
    2: {  # Gemini
        "detailed_personality": {
            "core_traits": "Gemini individuals are intellectual chameleons with insatiable curiosity about the world. They possess quick wit, excellent communication skills, and the ability to adapt to any situation. Their dual nature allows them to see multiple perspectives.",
            "emotional_nature": "Emotionally versatile and changeable, they experience a wide range of feelings but may struggle with emotional depth. They prefer intellectual connections over purely emotional ones.",
            "mental_characteristics": "Brilliant, quick-thinking minds that excel at processing information rapidly. They're natural communicators who can explain complex concepts simply. Love learning and sharing knowledge.",
            "behavioral_patterns": "Restless and always seeking new experiences and information. They multitask naturally and can juggle multiple interests simultaneously. Social butterflies who thrive on interaction."
        },
        "strengths": [
            "Exceptional communication and social skills",
            "Quick wit and intellectual agility",
            "Adaptability to any situation or environment",
            "Natural curiosity and love for learning",
            "Ability to see multiple perspectives",
            "Excellent networking and relationship building",
            "Creative problem-solving abilities",
            "Youthful energy and enthusiasm"
        ],
        "weaknesses": [
            "Inconsistency and changeability in commitments",
            "Tendency toward superficiality in relationships",
            "Restlessness and difficulty with routine",
            "May spread themselves too thin across interests",
            "Can be unreliable or flaky with commitments",
            "Tendency to gossip or share information carelessly",
            "Difficulty with emotional depth and intimacy"
        ],
        "career_profile": {
            "ideal_work_environment": "Dynamic, intellectually stimulating environments with variety and social interaction. They need mental challenges and opportunities to communicate.",
            "leadership_style": "Collaborative, communicative leadership that brings people together. They lead through ideas and inspiration rather than authority.",
            "career_paths": {
                "communication_media": ["Journalist", "Writer", "Editor", "Radio Host", "Social Media Manager", "Content Creator"],
                "education_training": ["Teacher", "Professor", "Corporate Trainer", "Educational Consultant", "Curriculum Developer"],
                "sales_marketing": ["Sales Representative", "Marketing Manager", "Public Relations Specialist", "Advertising Executive"],
                "technology": ["Software Developer", "IT Consultant", "Data Analyst", "Technical Writer", "UX Designer"],
                "translation_interpretation": ["Translator", "Interpreter", "Language Teacher", "International Relations Specialist"]
            },
            "work_preferences": "Need variety and mental stimulation, prefer collaborative environments, work well under deadlines, require intellectual challenges"
        }
    },
    
    3: {  # Cancer
        "detailed_personality": {
            "core_traits": "Cancer individuals are the nurturers of the zodiac with deep emotional intelligence and strong family values. They possess remarkable intuition and the ability to create safe, comfortable environments for others.",
            "emotional_nature": "Highly emotional and sensitive, they feel deeply and remember emotional experiences vividly. Their moods can change like the tides, influenced by lunar cycles and emotional environment.",
            "mental_characteristics": "Intuitive, imaginative minds that rely on feelings as much as facts. Excellent memory, especially for emotional details. Think with their hearts and trust their instincts.",
            "behavioral_patterns": "Protective and nurturing toward loved ones, they create secure environments. They retreat into their 'shell' when hurt and may use indirect communication when upset."
        },
        "strengths": [
            "Exceptional emotional intelligence and empathy",
            "Strong nurturing and caregiving abilities",
            "Remarkable intuition and psychic sensitivity",
            "Excellent memory and attention to emotional details",
            "Loyalty and devotion to family and friends",
            "Creative and imaginative talents",
            "Ability to create comfortable, welcoming environments",
            "Strong protective instincts"
        ],
        "weaknesses": [
            "Overly emotional and moody behavior",
            "Tendency to be clingy or possessive",
            "Difficulty letting go of past hurts",
            "Can be manipulative through emotional means",
            "Pessimistic outlook during difficult times",
            "Overly cautious and fearful of change",
            "Indirect communication when upset"
        ],
        "career_profile": {
            "ideal_work_environment": "Supportive, family-like environments where they can care for others. They prefer stable, secure workplaces with emotional connection to their work.",
            "leadership_style": "Nurturing, supportive leadership that creates family-like team environments. They lead with empathy and emotional intelligence.",
            "career_paths": {
                "healthcare_caring": ["Nurse", "Doctor", "Therapist", "Social Worker", "Childcare Provider", "Elder Care Specialist"],
                "food_hospitality": ["Chef", "Restaurant Owner", "Hotel Manager", "Catering Business", "Food Blogger"],
                "real_estate_home": ["Real Estate Agent", "Interior Designer", "Home Stager", "Property Manager", "Mortgage Broker"],
                "creative_arts": ["Artist", "Photographer", "Writer", "Musician", "Art Therapist", "Creative Director"],
                "education_family": ["Elementary Teacher", "Family Counselor", "Child Psychologist", "Daycare Owner", "Parenting Coach"]
            },
            "work_preferences": "Need emotional connection to work, prefer helping professions, value job security, work well in supportive teams"
        }
    }
}

def enhance_sign_data(sign_index, base_data, enhancement_data):
    """Enhance a zodiac sign with detailed personality information"""
    enhanced = base_data.copy()
    
    # Add detailed personality
    if 'detailed_personality' in enhancement_data:
        enhanced['detailed_personality'] = enhancement_data['detailed_personality']
    
    # Replace basic traits with strengths/weaknesses
    if 'strengths' in enhancement_data:
        enhanced['strengths'] = enhancement_data['strengths']
    if 'weaknesses' in enhancement_data:
        enhanced['weaknesses'] = enhancement_data['weaknesses']
    
    # Enhance career profile
    if 'career_profile' in enhancement_data:
        enhanced['career_profile'] = enhancement_data['career_profile']
    
    return enhanced

if __name__ == "__main__":
    print("Enhancement data prepared for remaining zodiac signs")
    print("This data can be integrated into the main personality_traits.py file")

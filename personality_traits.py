"""
Comprehensive personality traits and characteristics for each Rashi (Moon Sign)
Based on traditional Vedic astrology principles
"""

class PersonalityTraits:
    def __init__(self):
        self.rashi_traits = {
            0: {  # Mesha (Aries)
                "name": "Mesha (Aries)",
                "element": "Fire",
                "ruling_planet": "Mars (Mangal)",
                "symbol": "Ram",
                "basic_nature": "Cardinal Fire Sign",
                "personality_overview": "Dynamic, energetic, and pioneering individuals with natural leadership qualities who thrive on challenges and new beginnings.",
                
                "detailed_personality": {
                    "core_traits": "Aries individuals are natural-born leaders with an unstoppable drive to succeed. They possess an infectious enthusiasm that motivates others and aren't afraid to take risks. Their pioneering spirit makes them excellent at starting new projects and ventures.",
                    "emotional_nature": "Emotionally direct and honest, they wear their hearts on their sleeves. Quick to anger but equally quick to forgive, they don't hold grudges. Their emotions are intense but short-lived.",
                    "mental_characteristics": "Sharp, quick-thinking minds that excel at making rapid decisions. They prefer action over prolonged analysis and trust their instincts. Highly competitive and always looking for the next challenge.",
                    "behavioral_patterns": "Impulsive by nature, they act first and think later. Natural risk-takers who aren't afraid of failure. They prefer to lead rather than follow and can become restless in subordinate positions."
                },
                
                "strengths": [
                    "Exceptional leadership abilities and natural charisma",
                    "Courage to face any challenge head-on",
                    "High energy levels and infectious enthusiasm",
                    "Quick decision-making and problem-solving skills",
                    "Honest and straightforward communication",
                    "Ability to inspire and motivate others",
                    "Resilience and ability to bounce back from setbacks",
                    "Innovation and pioneering spirit"
                ],
                
                "weaknesses": [
                    "Impulsiveness leading to hasty decisions",
                    "Short temper and aggressive tendencies",
                    "Impatience with slow progress or people",
                    "Tendency to be self-centered or inconsiderate",
                    "Difficulty completing long-term projects",
                    "Can be domineering and controlling",
                    "Insensitivity to others' emotions",
                    "Tendency to burn out from overexertion"
                ],
                
                "career_profile": {
                    "ideal_work_environment": "Fast-paced, challenging environments where they can lead and make independent decisions. They thrive in competitive settings and prefer roles with variety and excitement.",
                    "leadership_style": "Direct, decisive, and inspirational. They lead by example and aren't afraid to take risks. Can be demanding but also highly motivating to their teams.",
                    "career_paths": {
                        "executive_roles": ["CEO", "Entrepreneur", "Business Owner", "Department Head", "Project Manager"],
                        "action_oriented": ["Military Officer", "Police Officer", "Firefighter", "Emergency Medical Technician", "Surgeon"],
                        "competitive_fields": ["Professional Athlete", "Sales Manager", "Stock Trader", "Real Estate Developer", "Sports Coach"],
                        "creative_leadership": ["Film Director", "Creative Director", "Event Planner", "Marketing Executive", "Advertising Executive"],
                        "technical_innovation": ["Software Startup Founder", "Engineering Manager", "Research & Development Head", "Technology Consultant"]
                    },
                    "work_preferences": "Prefer autonomy, dislike micromanagement, need recognition for achievements, work best under pressure, require variety in tasks"
                },
                
                "relationships": {
                    "with_family": {
                        "as_child": "Energetic, sometimes rebellious, needs freedom to explore. May clash with authority but deeply loves family. Requires encouragement rather than criticism.",
                        "as_parent": "Encouraging and supportive of children's independence. Teaches courage and self-reliance. May be impatient with slow learners but fiercely protective.",
                        "as_sibling": "Protective older sibling or competitive younger one. Natural leader among siblings, sometimes bossy but always loyal.",
                        "family_dynamics": "Brings energy and excitement to family gatherings. May dominate conversations but also motivates family members to achieve their goals."
                    },
                    "with_friends": {
                        "friendship_style": "Loyal, protective, and always ready for adventure. They're the friend who will drop everything to help in an emergency.",
                        "social_behavior": "Natural leader in social groups, often the one organizing activities and outings. Enjoys competitive games and sports with friends.",
                        "friend_preferences": "Attracted to confident, independent people who can keep up with their energy. Respects friends who challenge them intellectually or physically.",
                        "potential_issues": "May be too dominating in friendships, impatient with friends' problems, or competitive to the point of conflict."
                    },
                    "romantic_relationships": {
                        "as_partner": "Passionate, romantic, and fiercely loyal. They love the chase and excitement of new relationships but can be equally devoted in long-term partnerships.",
                        "love_language": "Physical touch and acts of service. They show love through actions rather than words and appreciate partners who do the same.",
                        "relationship_needs": "Need a partner who can match their energy and independence. Require respect, admiration, and freedom within the relationship.",
                        "potential_challenges": "Can be possessive, impatient with partner's needs, or too focused on their own goals to nurture the relationship properly."
                    }
                },
                
                "compatibility": {
                    "love_matches": {
                        "excellent": [
                            {"sign": "Leo", "reason": "Both fire signs with natural leadership - passionate, dynamic partnership with mutual respect"},
                            {"sign": "Sagittarius", "reason": "Shared love for adventure and freedom - exciting, growth-oriented relationship"}
                        ],
                        "very_good": [
                            {"sign": "Gemini", "reason": "Mental stimulation and variety - keeps Aries interested and engaged"},
                            {"sign": "Aquarius", "reason": "Independent spirits who respect each other's freedom and individuality"}
                        ],
                        "good": [
                            {"sign": "Aries", "reason": "Understanding of each other's nature but may be too competitive"},
                            {"sign": "Libra", "reason": "Opposite sign attraction - balance between action and harmony"}
                        ],
                        "challenging": [
                            {"sign": "Cancer", "reason": "Different emotional needs - Aries' directness may hurt Cancer's sensitivity"},
                            {"sign": "Capricorn", "reason": "Different approaches to life - Aries' impulsiveness clashes with Capricorn's caution"},
                            {"sign": "Virgo", "reason": "Aries' spontaneity conflicts with Virgo's need for planning and perfection"}
                        ]
                    },
                    "friendship_matches": {
                        "best_friends": [
                            {"sign": "Leo", "reason": "Natural allies in leadership and adventure - loyal and supportive friendship"},
                            {"sign": "Sagittarius", "reason": "Perfect adventure companions - share love for travel and new experiences"},
                            {"sign": "Gemini", "reason": "Stimulating conversations and shared curiosity about life"}
                        ],
                        "good_friends": [
                            {"sign": "Aquarius", "reason": "Respect each other's independence and unique perspectives"},
                            {"sign": "Libra", "reason": "Aries provides direction while Libra brings balance and social grace"},
                            {"sign": "Scorpio", "reason": "Intense loyalty and mutual respect for each other's strength"}
                        ],
                        "supportive_friends": [
                            {"sign": "Taurus", "reason": "Taurus provides stability and grounding for Aries' impulsiveness"},
                            {"sign": "Pisces", "reason": "Pisces offers emotional support and creativity to balance Aries' directness"}
                        ]
                    }
                },
                
                "health_tendencies": [
                    "Generally strong constitution with high energy levels",
                    "Prone to head injuries, headaches, and migraines",
                    "May suffer from high blood pressure due to stress",
                    "Tendency towards accidents due to impulsiveness",
                    "Should watch for stress-related issues and burnout",
                    "May experience eye strain or vision problems",
                    "Prone to fever and inflammatory conditions"
                ],
                
                "lucky_elements": {
                    "colors": ["Red", "Orange", "Yellow", "Bright Pink"],
                    "numbers": [1, 8, 17, 26, 35],
                    "days": ["Tuesday", "Sunday"],
                    "gemstones": ["Red Coral", "Ruby", "Carnelian", "Bloodstone"],
                    "metals": ["Iron", "Steel"],
                    "flowers": ["Red Rose", "Geranium", "Honeysuckle"]
                }
            },
            
            1: {  # Vrishabha (Taurus)
                "name": "Vrishabha (Taurus)",
                "element": "Earth",
                "ruling_planet": "Venus (Shukra)",
                "symbol": "Bull",
                "basic_nature": "Fixed Earth Sign",
                "personality_overview": "Stable, practical, and pleasure-loving individuals with strong aesthetic sense and unwavering determination.",
                
                "detailed_personality": {
                    "core_traits": "Taurus individuals are the epitome of stability and reliability. They have an innate appreciation for beauty, comfort, and the finer things in life. Their steady, methodical approach to life makes them excellent at building lasting foundations.",
                    "emotional_nature": "Emotionally stable and consistent, they provide a calming presence to others. Slow to anger but when provoked, their temper can be formidable. They value security and comfort in emotional relationships.",
                    "mental_characteristics": "Practical, methodical thinkers who prefer proven methods over experimental approaches. They have excellent memory and concentration abilities. Patient learners who master skills thoroughly.",
                    "behavioral_patterns": "Creatures of habit who prefer routine and predictability. They move at their own pace and resist being rushed. Value quality over quantity in all aspects of life."
                },
                
                "strengths": [
                    "Exceptional reliability and dependability",
                    "Strong determination and persistence",
                    "Excellent financial management skills",
                    "Natural aesthetic sense and artistic abilities",
                    "Loyal and devoted in relationships",
                    "Practical problem-solving approach",
                    "Calm and composed under pressure",
                    "Strong work ethic and dedication"
                ],
                
                "weaknesses": [
                    "Extreme stubbornness and resistance to change",
                    "Possessiveness in relationships and with belongings",
                    "Tendency toward materialism and overindulgence",
                    "Can be lazy or complacent when comfortable",
                    "Difficulty adapting to new situations",
                    "May hold grudges for extended periods",
                    "Overly cautious, missing opportunities"
                ],
                
                "career_profile": {
                    "ideal_work_environment": "Stable, comfortable environments with clear expectations and routines. They prefer traditional, established companies over startups and value job security highly.",
                    "leadership_style": "Steady, reliable leadership that builds consensus. They lead by example and create stable, productive work environments. Patient with team development.",
                    "career_paths": {
                        "financial_sector": ["Banking Executive", "Financial Advisor", "Investment Manager", "Insurance Agent", "Accountant"],
                        "creative_arts": ["Interior Designer", "Fashion Designer", "Musician", "Chef", "Art Dealer", "Jewelry Designer"],
                        "real_estate": ["Property Developer", "Real Estate Agent", "Construction Manager", "Architect", "Urban Planner"],
                        "luxury_hospitality": ["Hotel Manager", "Restaurant Owner", "Spa Director", "Event Planner", "Travel Consultant"],
                        "agriculture_nature": ["Farmer", "Landscape Designer", "Botanist", "Environmental Consultant", "Organic Food Producer"]
                    },
                    "work_preferences": "Value job security, prefer steady income over high-risk high-reward, work well in teams, need comfortable work environment, appreciate recognition for consistency"
                },
                
                "relationships": {
                    "with_family": {
                        "as_child": "Well-behaved, reliable, and affectionate. May be stubborn about rules but generally compliant. Values family traditions and stability.",
                        "as_parent": "Nurturing, provides material security, teaches practical values. May be overprotective and resistant to children's independence.",
                        "as_sibling": "Steady, supportive presence in the family. Often the peacemaker, reliable for help and advice. May be possessive of family attention.",
                        "family_dynamics": "Creates stability and comfort in family settings. Often the one maintaining family traditions and organizing gatherings."
                    },
                    "with_friends": {
                        "friendship_style": "Loyal, dependable friends who are always there in times of need. They prefer small, close-knit friend groups over large social circles.",
                        "social_behavior": "Enjoys comfortable, relaxed social settings. Prefers intimate gatherings over large parties. Often the host who creates welcoming environments.",
                        "friend_preferences": "Attracted to genuine, down-to-earth people who share their values. Appreciates friends who are reliable and honest.",
                        "potential_issues": "May be possessive of friends, resistant to friends' changes, or too set in social routines to accommodate others' preferences."
                    },
                    "romantic_relationships": {
                        "as_partner": "Devoted, sensual, and committed partners who provide stability and security. They express love through physical affection and material care.",
                        "love_language": "Physical touch and gifts. They show love through cooking, providing comfort, and creating beautiful shared spaces.",
                        "relationship_needs": "Need security, loyalty, and physical affection. Require partners who appreciate their steady nature and don't try to rush them.",
                        "potential_challenges": "Can be possessive, jealous, or too resistant to relationship changes and growth."
                    }
                },
                
                "compatibility": {
                    "love_matches": {
                        "excellent": [
                            {"sign": "Virgo", "reason": "Both earth signs value stability and practicality - harmonious, grounded partnership"},
                            {"sign": "Capricorn", "reason": "Shared values of security and tradition - builds strong, lasting relationships"}
                        ],
                        "very_good": [
                            {"sign": "Cancer", "reason": "Both value home, family, and security - nurturing, comfortable relationship"},
                            {"sign": "Pisces", "reason": "Taurus provides stability while Pisces brings creativity and emotional depth"}
                        ],
                        "good": [
                            {"sign": "Taurus", "reason": "Understanding of each other's needs but may become too comfortable and stagnant"},
                            {"sign": "Scorpio", "reason": "Opposite sign attraction - intense passion but potential power struggles"}
                        ],
                        "challenging": [
                            {"sign": "Leo", "reason": "Different values - Leo's need for excitement clashes with Taurus' preference for stability"},
                            {"sign": "Aquarius", "reason": "Taurus' traditionalism conflicts with Aquarius' need for change and innovation"},
                            {"sign": "Sagittarius", "reason": "Taurus' need for security conflicts with Sagittarius' love of freedom and adventure"}
                        ]
                    },
                    "friendship_matches": {
                        "best_friends": [
                            {"sign": "Virgo", "reason": "Share practical approach to life and attention to detail - reliable, supportive friendship"},
                            {"sign": "Cancer", "reason": "Both value comfort and security - create nurturing, lasting friendships"},
                            {"sign": "Capricorn", "reason": "Mutual respect for each other's reliability and traditional values"}
                        ],
                        "good_friends": [
                            {"sign": "Pisces", "reason": "Taurus provides grounding while Pisces offers emotional support and creativity"},
                            {"sign": "Scorpio", "reason": "Deep, loyal friendship with mutual respect for each other's determination"},
                            {"sign": "Libra", "reason": "Both ruled by Venus - share appreciation for beauty and harmony"}
                        ],
                        "supportive_friends": [
                            {"sign": "Aries", "reason": "Aries brings excitement and motivation to Taurus' steady nature"},
                            {"sign": "Gemini", "reason": "Gemini provides mental stimulation and variety to Taurus' routine"}
                        ]
                    }
                },
                
                "health_tendencies": [
                    "Generally robust health with strong constitution",
                    "Prone to throat, neck, and thyroid problems",
                    "May gain weight easily due to love of food",
                    "Should watch for diabetes and metabolic issues",
                    "Tendency towards respiratory problems",
                    "May suffer from stiff neck and shoulder tension",
                    "Prone to overindulgence in food and drink"
                ],
                
                "lucky_elements": {
                    "colors": ["Green", "Pink", "White", "Earth Tones"],
                    "numbers": [2, 6, 15, 24, 33],
                    "days": ["Friday", "Monday"],
                    "gemstones": ["Diamond", "Emerald", "White Sapphire", "Rose Quartz"],
                    "metals": ["Copper", "Silver"],
                    "flowers": ["Rose", "Lily", "Poppy"]
                }
            },
            
            2: {  # Mithuna (Gemini)
                "name": "Mithuna (Gemini)",
                "element": "Air",
                "ruling_planet": "Mercury (Budh)",
                "symbol": "Twins",
                "basic_nature": "Mutable Air Sign",
                "personality_overview": "Intellectual, communicative, and versatile individuals with quick wit, adaptability, and insatiable curiosity about the world.",
                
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
                },
                
                "relationships": {
                    "with_family": {
                        "as_child": "Curious, talkative, and eager to learn. May be restless and need constant mental stimulation. Often the family communicator and information gatherer.",
                        "as_parent": "Encouraging of learning and communication. Teaches children to be curious and open-minded. May struggle with consistency in discipline.",
                        "as_sibling": "The communicator and mediator among siblings. Often brings news and connects family members. May be seen as the 'social butterfly' of the family.",
                        "family_dynamics": "Brings energy, communication, and variety to family life. Often the one sharing news and keeping everyone connected."
                    },
                    "with_friends": {
                        "friendship_style": "Social, communicative friends who love to share ideas and experiences. They're the friend who knows everyone and connects different social circles.",
                        "social_behavior": "Natural networkers who enjoy meeting new people and learning about different perspectives. They're often the life of the party with their wit and humor.",
                        "friend_preferences": "Attracted to intelligent, interesting people who can engage in stimulating conversations. Enjoys friends from diverse backgrounds and interests.",
                        "potential_issues": "May be seen as superficial or unreliable. Can struggle with deep emotional support and may gossip unintentionally."
                    },
                    "romantic_relationships": {
                        "as_partner": "Intellectually stimulating, communicative partners who bring variety and excitement to relationships. They need mental connection as much as emotional.",
                        "love_language": "Words of affirmation and quality time through conversation. They express love through communication and shared intellectual experiences.",
                        "relationship_needs": "Need intellectual stimulation, variety, and freedom to explore interests. Require partners who can engage in meaningful conversations.",
                        "potential_challenges": "May struggle with emotional depth, can be inconsistent in attention, or become bored if the relationship lacks mental stimulation."
                    }
                },
                
                "compatibility": {
                    "love_matches": {
                        "excellent": [
                            {"sign": "Libra", "reason": "Both air signs who love communication and intellectual connection - harmonious, balanced partnership"},
                            {"sign": "Aquarius", "reason": "Shared love for ideas and freedom - stimulating, progressive relationship with mutual respect for independence"}
                        ],
                        "very_good": [
                            {"sign": "Aries", "reason": "Aries provides direction while Gemini brings variety - exciting, dynamic partnership"},
                            {"sign": "Leo", "reason": "Leo's confidence attracts Gemini while Gemini provides intellectual stimulation and variety"}
                        ],
                        "good": [
                            {"sign": "Gemini", "reason": "Understanding of each other's need for variety but may lack stability"},
                            {"sign": "Sagittarius", "reason": "Opposite sign attraction - Gemini's details balance Sagittarius' big picture thinking"}
                        ],
                        "challenging": [
                            {"sign": "Virgo", "reason": "Gemini's scattered approach conflicts with Virgo's need for order and perfection"},
                            {"sign": "Pisces", "reason": "Gemini's intellectual approach may seem cold to emotional, intuitive Pisces"},
                            {"sign": "Cancer", "reason": "Gemini's changeability may threaten Cancer's need for emotional security"}
                        ]
                    },
                    "friendship_matches": {
                        "best_friends": [
                            {"sign": "Libra", "reason": "Perfect intellectual companions who enjoy socializing and discussing ideas"},
                            {"sign": "Aquarius", "reason": "Share love for innovation and unique perspectives - stimulating, progressive friendship"},
                            {"sign": "Aries", "reason": "Aries brings excitement while Gemini provides variety and intellectual stimulation"}
                        ],
                        "good_friends": [
                            {"sign": "Leo", "reason": "Leo appreciates Gemini's wit while Gemini enjoys Leo's confidence and warmth"},
                            {"sign": "Sagittarius", "reason": "Both love learning and exploring - great companions for intellectual adventures"},
                            {"sign": "Scorpio", "reason": "Scorpio's depth intrigues Gemini while Gemini brings lightness to Scorpio's intensity"}
                        ],
                        "supportive_friends": [
                            {"sign": "Taurus", "reason": "Taurus provides stability and grounding for Gemini's restless energy"},
                            {"sign": "Virgo", "reason": "Virgo's attention to detail complements Gemini's big-picture thinking"}
                        ]
                    }
                },
                
                "health_tendencies": [
                    "Generally good health but prone to nervous system issues",
                    "Respiratory problems and allergies",
                    "May suffer from anxiety and stress-related disorders",
                    "Shoulder, arm, and hand problems from overuse",
                    "Should watch for nervous exhaustion and burnout",
                    "Prone to insomnia due to overactive mind",
                    "May experience digestive issues from irregular eating"
                ],
                
                "lucky_elements": {
                    "colors": ["Yellow", "Green", "Orange", "Light Blue"],
                    "numbers": [3, 12, 21, 30, 39],
                    "days": ["Wednesday", "Friday"],
                    "gemstones": ["Emerald", "Peridot", "Aquamarine", "Citrine"],
                    "metals": ["Mercury", "Silver"],
                    "flowers": ["Lavender", "Lily of the Valley", "Daffodil"]
                }
            },
            
            3: {  # Karka (Cancer)
                "name": "Karka (Cancer)",
                "element": "Water",
                "ruling_planet": "Moon (Chandra)",
                "symbol": "Crab",
                "basic_nature": "Cardinal Water Sign",
                "personality_overview": "Emotional, nurturing, and intuitive individuals with strong family values.",
                "positive_traits": [
                    "Highly intuitive and psychic abilities",
                    "Nurturing and caring nature",
                    "Strong emotional intelligence",
                    "Excellent memory, especially for emotions",
                    "Protective of loved ones",
                    "Creative and imaginative",
                    "Loyal and devoted",
                    "Good homemakers and family-oriented"
                ],
                "negative_traits": [
                    "Can be overly emotional and moody",
                    "Tendency to be clingy or possessive",
                    "May hold onto past hurts",
                    "Can be manipulative through emotions",
                    "Sometimes pessimistic or negative",
                    "May be overly cautious or fearful",
                    "Can be indirect in communication"
                ],
                "career_inclinations": [
                    "Healthcare and nursing",
                    "Childcare and education",
                    "Food and hospitality industry",
                    "Real estate and home-related businesses",
                    "Psychology and counseling",
                    "Arts and creative fields",
                    "Social work and caregiving"
                ],
                "relationships": {
                    "as_partner": "Deeply caring, emotionally supportive, but can be clingy",
                    "as_friend": "Loyal, understanding, always ready to listen and help",
                    "as_parent": "Extremely nurturing, protective, creates warm home environment"
                },
                "health_tendencies": [
                    "Digestive system issues",
                    "Prone to emotional eating",
                    "Breast and chest area problems",
                    "Water retention and bloating",
                    "Should watch for depression and mood disorders"
                ],
                "lucky_elements": {
                    "colors": ["White", "Silver", "Sea Green"],
                    "numbers": [2, 7, 16, 25],
                    "days": ["Monday", "Thursday"],
                    "gemstones": ["Pearl", "Moonstone", "Silver"]
                }
            },
            
            4: {  # Simha (Leo)
                "name": "Simha (Leo)",
                "element": "Fire",
                "ruling_planet": "Sun (Surya)",
                "symbol": "Lion",
                "basic_nature": "Fixed Fire Sign",
                "personality_overview": "Confident, generous, and charismatic individuals with natural leadership abilities and a flair for the dramatic.",
                
                "detailed_personality": {
                    "core_traits": "Leo individuals are natural performers with magnetic personalities that draw others to them. They possess an innate sense of dignity and pride, combined with generous hearts and creative spirits. Their confidence and warmth make them natural leaders.",
                    "emotional_nature": "Warm-hearted and generous with their emotions, they love deeply and expect the same in return. They need appreciation and recognition to thrive emotionally. Pride is both their strength and potential weakness.",
                    "mental_characteristics": "Creative, optimistic thinkers who see the big picture. They have strong intuition and natural wisdom. Prefer inspiring others rather than getting bogged down in details.",
                    "behavioral_patterns": "Natural performers who enjoy being the center of attention. They're generous with praise and gifts, expect loyalty and admiration in return. Have a strong sense of personal honor and dignity."
                },
                
                "strengths": [
                    "Natural charisma and magnetic personality",
                    "Exceptional leadership and inspiring abilities",
                    "Generous heart and willingness to help others",
                    "Strong creative and artistic talents",
                    "Unwavering loyalty to loved ones",
                    "Optimistic outlook and positive energy",
                    "Confidence and self-assurance",
                    "Natural ability to motivate and encourage others"
                ],
                
                "weaknesses": [
                    "Excessive pride and ego sensitivity",
                    "Need for constant attention and admiration",
                    "Can be domineering and controlling",
                    "Tendency toward arrogance and superiority",
                    "Difficulty accepting criticism or failure",
                    "May be overly dramatic or theatrical",
                    "Can be extravagant and financially irresponsible"
                ],
                
                "career_profile": {
                    "ideal_work_environment": "Creative, dynamic environments where they can showcase their talents and lead others. They thrive in positions of authority and recognition.",
                    "leadership_style": "Inspirational, charismatic leadership that motivates through enthusiasm and vision. They lead with confidence and expect loyalty from their team.",
                    "career_paths": {
                        "entertainment_arts": ["Actor", "Director", "Musician", "Dancer", "Theater Producer", "Art Gallery Owner"],
                        "leadership_roles": ["CEO", "Executive Director", "Team Leader", "Department Head", "Motivational Speaker"],
                        "creative_industries": ["Fashion Designer", "Creative Director", "Event Planner", "Marketing Executive", "Brand Manager"],
                        "public_service": ["Politician", "Public Speaker", "Community Leader", "Diplomat", "Social Activist"],
                        "luxury_lifestyle": ["Luxury Brand Manager", "High-end Retail", "Jewelry Designer", "Interior Designer", "Travel Consultant"]
                    },
                    "work_preferences": "Need recognition and appreciation, prefer leadership roles, work best when inspired, require creative freedom, value prestigious positions"
                },
                
                "relationships": {
                    "with_family": {
                        "as_child": "Confident, attention-seeking, natural performer in family settings. Needs praise and encouragement to thrive. May compete for family spotlight.",
                        "as_parent": "Proud, encouraging parent who wants the best for their children. Teaches confidence and self-worth. May have high expectations and live vicariously through children's achievements.",
                        "as_sibling": "Protective, generous sibling who often takes leadership role. May be competitive but deeply loyal. Enjoys organizing family activities and celebrations.",
                        "family_dynamics": "Brings warmth, celebration, and drama to family life. Often the one organizing special occasions and creating memorable moments."
                    },
                    "with_friends": {
                        "friendship_style": "Generous, loyal friends who love to entertain and create memorable experiences. They're the friend who throws the best parties and celebrations.",
                        "social_behavior": "Natural social leaders who enjoy being surrounded by admiring friends. They're generous hosts and love to treat friends to special experiences.",
                        "friend_preferences": "Attracted to confident, interesting people who appreciate their generosity and charisma. Enjoys friends who can match their energy and enthusiasm.",
                        "potential_issues": "May dominate friendships, expect constant admiration, or become jealous if friends don't give them enough attention."
                    },
                    "romantic_relationships": {
                        "as_partner": "Romantic, passionate, and generous partners who love to spoil their loved ones. They bring excitement, warmth, and loyalty to relationships.",
                        "love_language": "Words of affirmation and gifts. They need to be praised and appreciated, and they express love through grand gestures and thoughtful presents.",
                        "relationship_needs": "Need admiration, loyalty, and appreciation from their partner. Require romance, excitement, and to feel special and valued.",
                        "potential_challenges": "Can be demanding of attention, jealous of partner's other relationships, or too focused on their own needs to nurture their partner properly."
                    }
                },
                
                "compatibility": {
                    "love_matches": {
                        "excellent": [
                            {"sign": "Aries", "reason": "Both fire signs with natural leadership - passionate, dynamic partnership with mutual respect and admiration"},
                            {"sign": "Sagittarius", "reason": "Shared optimism and love for adventure - exciting, growth-oriented relationship with mutual inspiration"}
                        ],
                        "very_good": [
                            {"sign": "Gemini", "reason": "Mental stimulation and social compatibility - Gemini appreciates Leo's confidence while providing intellectual variety"},
                            {"sign": "Libra", "reason": "Both love beauty and social harmony - elegant, romantic partnership with mutual appreciation"}
                        ],
                        "good": [
                            {"sign": "Leo", "reason": "Understanding of each other's need for attention but may compete for spotlight"},
                            {"sign": "Aquarius", "reason": "Opposite sign attraction - Leo's warmth balances Aquarius' detachment, but may clash over attention needs"}
                        ],
                        "challenging": [
                            {"sign": "Taurus", "reason": "Different values - Leo's need for excitement clashes with Taurus' preference for stability"},
                            {"sign": "Scorpio", "reason": "Power struggles and jealousy issues - both are strong-willed and possessive"},
                            {"sign": "Virgo", "reason": "Leo's dramatic nature conflicts with Virgo's practical, critical approach"}
                        ]
                    },
                    "friendship_matches": {
                        "best_friends": [
                            {"sign": "Aries", "reason": "Natural allies in leadership and adventure - loyal, supportive friendship with shared enthusiasm"},
                            {"sign": "Sagittarius", "reason": "Perfect companions for fun and adventure - share optimism and love for life"},
                            {"sign": "Gemini", "reason": "Stimulating, entertaining friendship with lots of laughter and social activities"}
                        ],
                        "good_friends": [
                            {"sign": "Libra", "reason": "Both appreciate beauty and social harmony - elegant, cultured friendship"},
                            {"sign": "Aquarius", "reason": "Leo provides warmth while Aquarius offers unique perspectives and independence"},
                            {"sign": "Cancer", "reason": "Cancer provides emotional support while Leo brings confidence and protection"}
                        ],
                        "supportive_friends": [
                            {"sign": "Virgo", "reason": "Virgo provides practical support and attention to detail that Leo appreciates"},
                            {"sign": "Capricorn", "reason": "Capricorn offers stability and grounding for Leo's dramatic tendencies"}
                        ]
                    }
                },
                
                "health_tendencies": [
                    "Generally strong constitution with good vitality",
                    "Heart and circulatory system vulnerabilities",
                    "Back and spine problems, especially lower back",
                    "May suffer from high blood pressure due to stress",
                    "Should watch for stress-related heart conditions",
                    "Prone to eye strain and vision problems",
                    "May experience issues with overexertion and burnout"
                ],
                
                "lucky_elements": {
                    "colors": ["Gold", "Orange", "Red", "Yellow"],
                    "numbers": [1, 4, 10, 19, 28],
                    "days": ["Sunday", "Tuesday"],
                    "gemstones": ["Ruby", "Sunstone", "Citrine", "Amber"],
                    "metals": ["Gold", "Brass"],
                    "flowers": ["Sunflower", "Marigold", "Orange Blossom"]
                }
            },
            
            5: {  # Kanya (Virgo)
                "name": "Kanya (Virgo)",
                "element": "Earth",
                "ruling_planet": "Mercury (Budh)",
                "symbol": "Virgin/Maiden",
                "basic_nature": "Mutable Earth Sign",
                "personality_overview": "Analytical, practical, and service-oriented individuals with attention to detail.",
                "positive_traits": [
                    "Highly analytical and detail-oriented",
                    "Practical and efficient",
                    "Service-oriented and helpful",
                    "Reliable and hardworking",
                    "Excellent organizational skills",
                    "Health-conscious and clean",
                    "Modest and humble",
                    "Good problem-solving abilities"
                ],
                "negative_traits": [
                    "Can be overly critical and perfectionist",
                    "May worry excessively",
                    "Sometimes nitpicky about small details",
                    "Can be shy or reserved",
                    "May lack confidence in abilities",
                    "Tendency to be pessimistic",
                    "Can be inflexible about methods"
                ],
                "career_inclinations": [
                    "Healthcare and medicine",
                    "Accounting and bookkeeping",
                    "Research and analysis",
                    "Quality control and inspection",
                    "Administrative and clerical work",
                    "Nutrition and dietetics",
                    "Library and information sciences"
                ],
                "relationships": {
                    "as_partner": "Devoted, practical, supportive, but may be critical",
                    "as_friend": "Reliable, helpful, always ready to assist with practical matters",
                    "as_parent": "Caring, teaches discipline and responsibility, focuses on education"
                },
                "health_tendencies": [
                    "Generally health-conscious",
                    "Digestive and intestinal problems",
                    "Nervous system disorders",
                    "May suffer from anxiety and worry",
                    "Should watch for eating disorders"
                ],
                "lucky_elements": {
                    "colors": ["Green", "Brown", "Navy Blue"],
                    "numbers": [3, 6, 15, 24],
                    "days": ["Wednesday", "Friday"],
                    "gemstones": ["Emerald", "Peridot", "Sapphire"]
                }
            },
            
            6: {  # Tula (Libra)
                "name": "Tula (Libra)",
                "element": "Air",
                "ruling_planet": "Venus (Shukra)",
                "symbol": "Scales/Balance",
                "basic_nature": "Cardinal Air Sign",
                "personality_overview": "Diplomatic, harmonious, and aesthetic individuals who seek balance and beauty.",
                "positive_traits": [
                    "Natural diplomats and peacemakers",
                    "Strong sense of justice and fairness",
                    "Charming and socially graceful",
                    "Excellent aesthetic sense",
                    "Cooperative and team-oriented",
                    "Good listeners and mediators",
                    "Romantic and relationship-focused",
                    "Balanced and moderate approach"
                ],
                "negative_traits": [
                    "Can be indecisive and hesitant",
                    "May avoid confrontation excessively",
                    "Sometimes superficial or vain",
                    "Can be dependent on others' approval",
                    "May procrastinate on decisions",
                    "Tendency to be people-pleasing",
                    "Can be manipulative to maintain harmony"
                ],
                "career_inclinations": [
                    "Law and legal services",
                    "Diplomacy and international relations",
                    "Arts and design",
                    "Fashion and beauty industry",
                    "Counseling and mediation",
                    "Public relations and marketing",
                    "Interior design and decoration"
                ],
                "relationships": {
                    "as_partner": "Romantic, harmonious, seeks partnership, but may be indecisive",
                    "as_friend": "Diplomatic, fair, good at resolving conflicts between others",
                    "as_parent": "Teaches fairness and cooperation, creates harmonious home"
                },
                "health_tendencies": [
                    "Generally balanced health",
                    "Kidney and bladder problems",
                    "Lower back issues",
                    "Skin problems and allergies",
                    "Should watch for diabetes and hormonal imbalances"
                ],
                "lucky_elements": {
                    "colors": ["Pink", "Blue", "Green"],
                    "numbers": [6, 15, 24, 33],
                    "days": ["Friday", "Saturday"],
                    "gemstones": ["Diamond", "Opal", "Blue Sapphire"]
                }
            },
            
            7: {  # Vrishchika (Scorpio)
                "name": "Vrishchika (Scorpio)",
                "element": "Water",
                "ruling_planet": "Mars (Mangal)",
                "symbol": "Scorpion",
                "basic_nature": "Fixed Water Sign",
                "personality_overview": "Intense, mysterious, and transformative individuals with deep emotional depth.",
                "positive_traits": [
                    "Highly intuitive and psychic abilities",
                    "Determined and persistent",
                    "Loyal and devoted once trust is earned",
                    "Excellent investigators and researchers",
                    "Strong willpower and self-control",
                    "Transformative and regenerative abilities",
                    "Passionate and intense in all endeavors",
                    "Natural healers and counselors"
                ],
                "negative_traits": [
                    "Can be secretive and mysterious",
                    "May hold grudges for long periods",
                    "Sometimes jealous and possessive",
                    "Can be vindictive when hurt",
                    "Tendency to be suspicious of others",
                    "May be manipulative or controlling",
                    "Can be obsessive about certain things"
                ],
                "career_inclinations": [
                    "Psychology and psychiatry",
                    "Investigation and detective work",
                    "Surgery and medicine",
                    "Research and analysis",
                    "Occult and metaphysical studies",
                    "Insurance and risk assessment",
                    "Transformation and healing professions"
                ],
                "relationships": {
                    "as_partner": "Intensely loyal, passionate, but can be jealous and possessive",
                    "as_friend": "Loyal to the end, protective, but takes time to trust",
                    "as_parent": "Protective, teaches resilience, helps children face life's challenges"
                },
                "health_tendencies": [
                    "Strong recuperative powers",
                    "Reproductive system issues",
                    "Prone to infections and inflammations",
                    "May suffer from piles and urinary problems",
                    "Should watch for sexually transmitted diseases"
                ],
                "lucky_elements": {
                    "colors": ["Deep Red", "Maroon", "Black"],
                    "numbers": [4, 13, 22, 31],
                    "days": ["Tuesday", "Thursday"],
                    "gemstones": ["Red Coral", "Bloodstone", "Garnet"]
                }
            },
            
            8: {  # Dhanu (Sagittarius)
                "name": "Dhanu (Sagittarius)",
                "element": "Fire",
                "ruling_planet": "Jupiter (Guru)",
                "symbol": "Archer/Bow and Arrow",
                "basic_nature": "Mutable Fire Sign",
                "personality_overview": "Optimistic, philosophical, and adventurous individuals who seek truth and knowledge.",
                "positive_traits": [
                    "Optimistic and positive outlook",
                    "Love for learning and philosophy",
                    "Adventurous and travel-loving",
                    "Honest and straightforward",
                    "Generous and charitable",
                    "Independent and freedom-loving",
                    "Good teachers and mentors",
                    "Broad-minded and tolerant"
                ],
                "negative_traits": [
                    "Can be tactless and blunt",
                    "May be restless and impatient",
                    "Sometimes irresponsible or careless",
                    "Can be dogmatic about beliefs",
                    "May lack attention to detail",
                    "Tendency to over-promise",
                    "Can be judgmental of others"
                ],
                "career_inclinations": [
                    "Teaching and education",
                    "Travel and tourism industry",
                    "Publishing and writing",
                    "Law and legal services",
                    "Religious and spiritual guidance",
                    "Sports and outdoor activities",
                    "International business and trade"
                ],
                "relationships": {
                    "as_partner": "Adventurous, honest, needs freedom, but may be commitment-shy",
                    "as_friend": "Fun, inspiring, great travel companion, always optimistic",
                    "as_parent": "Encouraging, teaches independence, broadens children's horizons"
                },
                "health_tendencies": [
                    "Generally good health and vitality",
                    "Hip and thigh problems",
                    "Liver and gallbladder issues",
                    "May suffer from sciatica",
                    "Should watch for weight gain and diabetes"
                ],
                "lucky_elements": {
                    "colors": ["Yellow", "Orange", "Purple"],
                    "numbers": [3, 9, 18, 27],
                    "days": ["Thursday", "Sunday"],
                    "gemstones": ["Yellow Sapphire", "Topaz", "Turquoise"]
                }
            },
            
            9: {  # Makara (Capricorn)
                "name": "Makara (Capricorn)",
                "element": "Earth",
                "ruling_planet": "Saturn (Shani)",
                "symbol": "Goat/Sea-Goat",
                "basic_nature": "Cardinal Earth Sign",
                "personality_overview": "Ambitious, disciplined, and practical individuals who work steadily toward their goals.",
                "positive_traits": [
                    "Highly ambitious and goal-oriented",
                    "Disciplined and hardworking",
                    "Practical and realistic approach",
                    "Excellent organizational abilities",
                    "Patient and persistent",
                    "Responsible and reliable",
                    "Good with authority and management",
                    "Strong sense of duty and tradition"
                ],
                "negative_traits": [
                    "Can be overly serious or pessimistic",
                    "May be too rigid or inflexible",
                    "Sometimes cold or emotionally distant",
                    "Can be overly critical of self and others",
                    "May be materialistic or status-conscious",
                    "Tendency to be workaholic",
                    "Can be unforgiving of mistakes"
                ],
                "career_inclinations": [
                    "Business and corporate management",
                    "Government and administration",
                    "Banking and finance",
                    "Engineering and construction",
                    "Law enforcement and military",
                    "Real estate and property",
                    "Traditional and established professions"
                ],
                "relationships": {
                    "as_partner": "Loyal, stable, provides security, but may be emotionally reserved",
                    "as_friend": "Reliable, practical advice-giver, loyal in long-term",
                    "as_parent": "Disciplined, teaches responsibility, high expectations for children"
                },
                "health_tendencies": [
                    "Generally strong constitution in later life",
                    "Bone and joint problems",
                    "Skin conditions and dryness",
                    "Knee and leg issues",
                    "Should watch for depression and arthritis"
                ],
                "lucky_elements": {
                    "colors": ["Black", "Dark Blue", "Brown"],
                    "numbers": [8, 17, 26, 35],
                    "days": ["Saturday", "Tuesday"],
                    "gemstones": ["Blue Sapphire", "Garnet", "Onyx"]
                }
            },
            
            10: {  # Kumbha (Aquarius)
                "name": "Kumbha (Aquarius)",
                "element": "Air",
                "ruling_planet": "Saturn (Shani)",
                "symbol": "Water Bearer",
                "basic_nature": "Fixed Air Sign",
                "personality_overview": "Independent, innovative, and humanitarian individuals who think ahead of their time.",
                "positive_traits": [
                    "Highly independent and original",
                    "Innovative and forward-thinking",
                    "Humanitarian and socially conscious",
                    "Friendly and sociable",
                    "Intellectual and analytical",
                    "Tolerant and open-minded",
                    "Good with technology and science",
                    "Loyal to friends and causes"
                ],
                "negative_traits": [
                    "Can be emotionally detached or aloof",
                    "May be unpredictable or erratic",
                    "Sometimes rebellious without cause",
                    "Can be stubborn about their ideas",
                    "May lack empathy for individual problems",
                    "Tendency to be impersonal",
                    "Can be eccentric or unconventional"
                ],
                "career_inclinations": [
                    "Technology and computer sciences",
                    "Social work and humanitarian causes",
                    "Science and research",
                    "Aviation and aerospace",
                    "Electronics and telecommunications",
                    "Alternative healing and therapies",
                    "Environmental and ecological work"
                ],
                "relationships": {
                    "as_partner": "Independent, loyal to friends, but may struggle with intimacy",
                    "as_friend": "Loyal, supportive of causes, enjoys intellectual discussions",
                    "as_parent": "Encourages independence, teaches tolerance, may be emotionally distant"
                },
                "health_tendencies": [
                    "Generally good health with unique constitution",
                    "Circulatory and blood disorders",
                    "Ankle and calf problems",
                    "Nervous system irregularities",
                    "Should watch for heart rhythm problems"
                ],
                "lucky_elements": {
                    "colors": ["Electric Blue", "Silver", "Grey"],
                    "numbers": [4, 8, 13, 22],
                    "days": ["Saturday", "Sunday"],
                    "gemstones": ["Blue Sapphire", "Amethyst", "Aquamarine"]
                }
            },
            
            11: {  # Meena (Pisces)
                "name": "Meena (Pisces)",
                "element": "Water",
                "ruling_planet": "Jupiter (Guru)",
                "symbol": "Two Fish",
                "basic_nature": "Mutable Water Sign",
                "personality_overview": "Compassionate, intuitive, and artistic individuals with deep spiritual inclinations.",
                "positive_traits": [
                    "Highly compassionate and empathetic",
                    "Strong intuitive and psychic abilities",
                    "Creative and artistic talents",
                    "Spiritual and philosophical nature",
                    "Adaptable and flexible",
                    "Selfless and sacrificing for others",
                    "Imaginative and dreamy",
                    "Healing and therapeutic abilities"
                ],
                "negative_traits": [
                    "Can be overly emotional or sensitive",
                    "May lack practical approach to life",
                    "Sometimes escapist or avoids reality",
                    "Can be indecisive or confused",
                    "May be taken advantage of by others",
                    "Tendency to be pessimistic or melancholic",
                    "Can be addictive personality"
                ],
                "career_inclinations": [
                    "Arts and creative fields",
                    "Healing and healthcare",
                    "Spiritual and religious work",
                    "Psychology and counseling",
                    "Music and entertainment",
                    "Photography and film",
                    "Social service and charity work"
                ],
                "relationships": {
                    "as_partner": "Deeply caring, romantic, intuitive, but may be overly dependent",
                    "as_friend": "Compassionate, understanding, always ready to help emotionally",
                    "as_parent": "Nurturing, creative, teaches compassion, but may lack discipline"
                },
                "health_tendencies": [
                    "Sensitive constitution",
                    "Feet and lymphatic system problems",
                    "Prone to allergies and infections",
                    "May suffer from depression or anxiety",
                    "Should watch for substance abuse tendencies"
                ],
                "lucky_elements": {
                    "colors": ["Sea Green", "Purple", "White"],
                    "numbers": [3, 7, 12, 16],
                    "days": ["Thursday", "Monday"],
                    "gemstones": ["Yellow Sapphire", "Pearl", "Aquamarine"]
                }
            }
        }

    def get_personality_profile(self, rashi_index):
        """Get complete personality profile for a given rashi"""
        if rashi_index in self.rashi_traits:
            return self.rashi_traits[rashi_index]
        else:
            return None

    def get_compatibility_overview(self, rashi_index):
        """Get comprehensive compatibility information"""
        compatibility_matrix = {
            0: {  # Aries
                "love_compatibility": {
                    "excellent": [4, 8],  # Leo, Sagittarius
                    "very_good": [2, 10],  # Gemini, Aquarius
                    "good": [0, 6],  # Aries, Libra
                    "challenging": [3, 9, 5]  # Cancer, Capricorn, Virgo
                },
                "friendship_compatibility": {
                    "best": [4, 8, 2],  # Leo, Sagittarius, Gemini
                    "good": [10, 6, 7],  # Aquarius, Libra, Scorpio
                    "supportive": [1, 11]  # Taurus, Pisces
                }
            },
            1: {  # Taurus
                "love_compatibility": {
                    "excellent": [5, 9],  # Virgo, Capricorn
                    "very_good": [3, 11],  # Cancer, Pisces
                    "good": [1, 7],  # Taurus, Scorpio
                    "challenging": [4, 10, 8]  # Leo, Aquarius, Sagittarius
                },
                "friendship_compatibility": {
                    "best": [5, 3, 9],  # Virgo, Cancer, Capricorn
                    "good": [11, 7, 6],  # Pisces, Scorpio, Libra
                    "supportive": [0, 2]  # Aries, Gemini
                }
            },
            2: {  # Gemini
                "love_compatibility": {
                    "excellent": [6, 10],  # Libra, Aquarius
                    "very_good": [0, 4],  # Aries, Leo
                    "good": [2, 8],  # Gemini, Sagittarius
                    "challenging": [5, 11, 3]  # Virgo, Pisces, Cancer
                },
                "friendship_compatibility": {
                    "best": [6, 10, 0],  # Libra, Aquarius, Aries
                    "good": [4, 8, 7],  # Leo, Sagittarius, Scorpio
                    "supportive": [1, 5]  # Taurus, Virgo
                }
            },
            3: {  # Cancer
                "love_compatibility": {
                    "excellent": [7, 11],  # Scorpio, Pisces
                    "very_good": [1, 5],  # Taurus, Virgo
                    "good": [3, 9],  # Cancer, Capricorn
                    "challenging": [0, 6, 4]  # Aries, Libra, Leo
                },
                "friendship_compatibility": {
                    "best": [7, 11, 1],  # Scorpio, Pisces, Taurus
                    "good": [5, 9, 4],  # Virgo, Capricorn, Leo
                    "supportive": [2, 6]  # Gemini, Libra
                }
            },
            4: {  # Leo
                "love_compatibility": {
                    "excellent": [0, 8],  # Aries, Sagittarius
                    "very_good": [2, 6],  # Gemini, Libra
                    "good": [4, 10],  # Leo, Aquarius
                    "challenging": [1, 7, 5]  # Taurus, Scorpio, Virgo
                },
                "friendship_compatibility": {
                    "best": [0, 8, 2],  # Aries, Sagittarius, Gemini
                    "good": [6, 10, 3],  # Libra, Aquarius, Cancer
                    "supportive": [5, 9]  # Virgo, Capricorn
                }
            },
            5: {  # Virgo
                "love_compatibility": {
                    "excellent": [1, 9],  # Taurus, Capricorn
                    "very_good": [3, 7],  # Cancer, Scorpio
                    "good": [5, 11],  # Virgo, Pisces
                    "challenging": [2, 8, 4]  # Gemini, Sagittarius, Leo
                },
                "friendship_compatibility": {
                    "best": [1, 9, 3],  # Taurus, Capricorn, Cancer
                    "good": [7, 11, 6],  # Scorpio, Pisces, Libra
                    "supportive": [4, 0]  # Leo, Aries
                }
            },
            6: {  # Libra
                "love_compatibility": {
                    "excellent": [2, 10],  # Gemini, Aquarius
                    "very_good": [4, 8],  # Leo, Sagittarius
                    "good": [6, 0],  # Libra, Aries
                    "challenging": [3, 9, 1]  # Cancer, Capricorn, Taurus
                },
                "friendship_compatibility": {
                    "best": [2, 10, 4],  # Gemini, Aquarius, Leo
                    "good": [8, 0, 5],  # Sagittarius, Aries, Virgo
                    "supportive": [1, 7]  # Taurus, Scorpio
                }
            },
            7: {  # Scorpio
                "love_compatibility": {
                    "excellent": [3, 11],  # Cancer, Pisces
                    "very_good": [1, 5],  # Taurus, Virgo
                    "good": [7, 9],  # Scorpio, Capricorn
                    "challenging": [4, 10, 2]  # Leo, Aquarius, Gemini
                },
                "friendship_compatibility": {
                    "best": [3, 11, 1],  # Cancer, Pisces, Taurus
                    "good": [5, 9, 0],  # Virgo, Capricorn, Aries
                    "supportive": [6, 8]  # Libra, Sagittarius
                }
            },
            8: {  # Sagittarius
                "love_compatibility": {
                    "excellent": [0, 4],  # Aries, Leo
                    "very_good": [6, 10],  # Libra, Aquarius
                    "good": [8, 2],  # Sagittarius, Gemini
                    "challenging": [5, 11, 1]  # Virgo, Pisces, Taurus
                },
                "friendship_compatibility": {
                    "best": [0, 4, 6],  # Aries, Leo, Libra
                    "good": [10, 2, 7],  # Aquarius, Gemini, Scorpio
                    "supportive": [3, 9]  # Cancer, Capricorn
                }
            },
            9: {  # Capricorn
                "love_compatibility": {
                    "excellent": [1, 5],  # Taurus, Virgo
                    "very_good": [7, 11],  # Scorpio, Pisces
                    "good": [9, 3],  # Capricorn, Cancer
                    "challenging": [0, 6, 4]  # Aries, Libra, Leo
                },
                "friendship_compatibility": {
                    "best": [1, 5, 7],  # Taurus, Virgo, Scorpio
                    "good": [11, 3, 8],  # Pisces, Cancer, Sagittarius
                    "supportive": [2, 10]  # Gemini, Aquarius
                }
            },
            10: {  # Aquarius
                "love_compatibility": {
                    "excellent": [2, 6],  # Gemini, Libra
                    "very_good": [0, 8],  # Aries, Sagittarius
                    "good": [10, 4],  # Aquarius, Leo
                    "challenging": [1, 7, 3]  # Taurus, Scorpio, Cancer
                },
                "friendship_compatibility": {
                    "best": [2, 6, 0],  # Gemini, Libra, Aries
                    "good": [8, 4, 5],  # Sagittarius, Leo, Virgo
                    "supportive": [9, 11]  # Capricorn, Pisces
                }
            },
            11: {  # Pisces
                "love_compatibility": {
                    "excellent": [3, 7],  # Cancer, Scorpio
                    "very_good": [1, 9],  # Taurus, Capricorn
                    "good": [11, 5],  # Pisces, Virgo
                    "challenging": [2, 8, 0]  # Gemini, Sagittarius, Aries
                },
                "friendship_compatibility": {
                    "best": [3, 7, 1],  # Cancer, Scorpio, Taurus
                    "good": [9, 5, 4],  # Capricorn, Virgo, Leo
                    "supportive": [6, 10]  # Libra, Aquarius
                }
            }
        }
        
        if rashi_index in compatibility_matrix:
            return compatibility_matrix[rashi_index]
        else:
            return None

    def get_detailed_compatibility(self, rashi_index, target_rashi_index):
        """Get detailed compatibility analysis between two rashis"""
        if rashi_index not in self.rashi_traits or target_rashi_index not in self.rashi_traits:
            return None
            
        source_rashi = self.rashi_traits[rashi_index]
        target_rashi = self.rashi_traits[target_rashi_index]
        
        # Get compatibility from source rashi's compatibility data
        if 'compatibility' in source_rashi:
            love_matches = source_rashi['compatibility']['love_matches']
            friend_matches = source_rashi['compatibility']['friendship_matches']
            
            # Find the compatibility level
            love_compatibility = "neutral"
            friendship_compatibility = "neutral"
            love_reason = ""
            friendship_reason = ""
            
            # Check love compatibility
            for level, matches in love_matches.items():
                for match in matches:
                    if match['sign'].lower() == target_rashi['name'].split('(')[1].split(')')[0].lower():
                        love_compatibility = level
                        love_reason = match['reason']
                        break
            
            # Check friendship compatibility
            for level, matches in friend_matches.items():
                for match in matches:
                    if match['sign'].lower() == target_rashi['name'].split('(')[1].split(')')[0].lower():
                        friendship_compatibility = level
                        friendship_reason = match['reason']
                        break
            
            return {
                "source_rashi": source_rashi['name'],
                "target_rashi": target_rashi['name'],
                "love_compatibility": {
                    "level": love_compatibility,
                    "reason": love_reason
                },
                "friendship_compatibility": {
                    "level": friendship_compatibility,
                    "reason": friendship_reason
                }
            }
        
        return None

# Example usage
if __name__ == "__main__":
    traits = PersonalityTraits()
    
    # Get personality profile for Aries (index 0)
    profile = traits.get_personality_profile(0)
    if profile:
        print(f"Personality Profile for {profile['name']}:")
        print(f"Element: {profile['element']}")
        print(f"Ruling Planet: {profile['ruling_planet']}")
        print(f"\nOverview: {profile['personality_overview']}")
        print(f"\nPositive Traits: {', '.join(profile['positive_traits'][:3])}")
        print(f"Career Inclinations: {', '.join(profile['career_inclinations'][:3])}")

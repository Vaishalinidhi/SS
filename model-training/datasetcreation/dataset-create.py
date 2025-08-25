import pandas as pd
import random
from datetime import date, timedelta

pythagorean_map = {
    'A': 1, 'J': 1, 'S': 1,
    'B': 2, 'K': 2, 'T': 2,
    'C': 3, 'L': 3, 'U': 3,
    'D': 4, 'M': 4, 'V': 4,
    'E': 5, 'N': 5, 'W': 5,
    'F': 6, 'O': 6, 'X': 6,
    'G': 7, 'P': 7, 'Y': 7,
    'H': 8, 'Q': 8, 'Z': 8,
    'I': 9, 'R': 9
}

vowels = "AEIOU"

# Expanded interpretations
interpretations = {
    1: {
        "traits": "Ambitious, independent, a born leader, and a pioneer. They are highly determined, self-reliant, and possess a strong will. They are often original thinkers and innovators.",
        "careers": "Entrepreneur, CEO, manager, military leader, inventor, engineer, freelancer.",
        "strengths": "Confidence, initiative, originality, courage.",
        "weaknesses": "Stubbornness, impatience, self-centeredness, difficulty working under authority.",
        "love": "Passionate but may struggle with compromise; needs a partner who respects independence.",
        "spiritual_path": "Learning to balance leadership with humility.",
        "life_lessons": "To lead without dominating, and to embrace cooperation as much as individuality."
    },
    2: {
        "traits": "Cooperative, sensitive, and a natural diplomat. They are peacemakers who seek harmony and balance. They are intuitive, compassionate, and excellent at mediation and partnership.",
        "careers": "Counselor, diplomat, teacher, nurse, artist, musician, mediator.",
        "strengths": "Empathy, patience, diplomacy, cooperation.",
        "weaknesses": "Over-sensitivity, dependency, avoidance of conflict.",
        "love": "Deeply caring and romantic, but may become overly dependent.",
        "spiritual_path": "Cultivating inner strength while maintaining harmony.",
        "life_lessons": "To balance self-reliance with partnership, and not lose their voice in relationships."
    },
    3: {
        "traits": "Creative, social, and communicative. They are optimistic and charming, with a strong ability to express themselves. They enjoy being the center of attention and inspire others with their enthusiasm.",
        "careers": "Writer, public speaker, actor, performer, marketing specialist, designer, social media manager.",
        "strengths": "Creativity, charisma, optimism, excellent communication.",
        "weaknesses": "Scattered focus, superficiality, avoidance of responsibility.",
        "love": "Playful and affectionate, but may struggle with commitment.",
        "spiritual_path": "Expressing divine creativity through joy and communication.",
        "life_lessons": "To focus their gifts constructively and use creativity for higher purpose."
    },
    4: {
        "traits": "Practical, disciplined, and hardworking. They are builders and organizers, seeking stability and security. They are reliable, methodical, and excel at creating strong foundations.",
        "careers": "Architect, engineer, project manager, accountant, construction worker, farmer, urban planner.",
        "strengths": "Discipline, loyalty, practicality, endurance.",
        "weaknesses": "Rigidity, stubbornness, narrow-mindedness.",
        "love": "Loyal and dependable partner, but may prioritize work over romance.",
        "spiritual_path": "Building inner stability and learning flexibility.",
        "life_lessons": "To balance discipline with adaptability and embrace change."
    },
    5: {
        "traits": "Adventurous, adaptable, and a lover of freedom. They are curious and enjoy change, often seeking new experiences. They are versatile and have a hard time with routine and confinement.",
        "careers": "Journalist, travel agent, salesperson, explorer, public relations, consultant, entertainer.",
        "strengths": "Adaptability, curiosity, charisma, versatility.",
        "weaknesses": "Restlessness, inconsistency, fear of commitment.",
        "love": "Exciting and spontaneous, but may avoid deep commitment.",
        "spiritual_path": "Finding freedom through inner growth rather than outer change.",
        "life_lessons": "To embrace discipline while maintaining freedom, and to use adaptability wisely."
    },
    6: {
        "traits": "Nurturing, responsible, and caring. They are highly compassionate and feel a strong sense of duty to others. They are family-oriented and find fulfillment in serving their community.",
        "careers": "Teacher, doctor, social worker, therapist, caregiver, homemaker, humanitarian.",
        "strengths": "Compassion, responsibility, harmony, protection.",
        "weaknesses": "Over-sacrifice, perfectionism, controlling nature.",
        "love": "Deeply loyal and devoted, sometimes overly protective.",
        "spiritual_path": "Balancing responsibility with self-care.",
        "life_lessons": "To love without over-controlling, and to set healthy boundaries."
    },
    7: {
        "traits": "Analytical, spiritual, and introspective. They are seekers of truth and knowledge, valuing wisdom over material possessions. They are often reserved and prefer solitude to study and contemplate.",
        "careers": "Scientist, researcher, philosopher, author, detective, spiritual guide, analyst.",
        "strengths": "Wisdom, intuition, depth, analytical thinking.",
        "weaknesses": "Isolation, skepticism, aloofness, overthinking.",
        "love": "Reserved but deeply loyal once trust is built.",
        "spiritual_path": "Developing faith and trust in the unseen.",
        "life_lessons": "To balance solitude with connection and share wisdom with others."
    },
    8: {
        "traits": "Ambitious, powerful, and a natural leader in business. They are great organizers and have a talent for managing money and resources. They are goal-oriented and have a strong drive for success.",
        "careers": "CEO, financier, investment banker, real estate agent, judge, politician, entrepreneur.",
        "strengths": "Power, ambition, resourcefulness, determination.",
        "weaknesses": "Materialism, arrogance, workaholism.",
        "love": "Protective and passionate, but may struggle with emotional vulnerability.",
        "spiritual_path": "Balancing material success with spiritual wisdom.",
        "life_lessons": "To use power for service, not domination."
    },
    9: {
        "traits": "Humanitarian, compassionate, and a visionary. They are old souls who care deeply for the world and its people. They are generous, self-sacrificing, and seek to make a positive impact.",
        "careers": "Philanthropist, human rights lawyer, activist, artist, professor, humanitarian aid worker, social reformer.",
        "strengths": "Compassion, generosity, wisdom, vision.",
        "weaknesses": "Over-sacrifice, emotional intensity, disillusionment.",
        "love": "Romantic and idealistic, but may expect too much.",
        "spiritual_path": "Serving humanity with unconditional love.",
        "life_lessons": "To give without losing themselves, and to let go of attachments."
    },
    11: {
        "traits": "Highly intuitive, spiritual, and inspiring. They possess a high level of perception and are often called upon to be teachers or motivators. They are charismatic and have a unique vision.",
        "careers": "Spiritual leader, healer, motivational speaker, innovator, artist, clairvoyant.",
        "strengths": "Intuition, charisma, inspiration, vision.",
        "weaknesses": "Nervous tension, over-sensitivity, fear of failure.",
        "love": "Deep and soulful, often attracting karmic relationships.",
        "spiritual_path": "Awakening higher consciousness and guiding others.",
        "life_lessons": "To trust their intuition and channel inspiration constructively."
    },
    22: {
        "traits": "The Master Builder. Practical idealists who can manifest grand visions into reality. They possess the intuition of the 11 and the practicality of the 4, capable of great achievements.",
        "careers": "Urban planner, CEO of a major non-profit, architect of a large-scale project, visionary leader.",
        "strengths": "Vision, practicality, leadership, masterful manifestation.",
        "weaknesses": "Pressure, fear of responsibility, tendency to overwork.",
        "love": "Deep and loyal, but may prioritize mission over relationships.",
        "spiritual_path": "Turning dreams into reality for the greater good.",
        "life_lessons": "To balance personal life with global mission, and not fear their own greatness."
    }
    ,
    33: {
        "traits": "The Master Teacher. Deeply compassionate, nurturing, and spiritually aware. They embody unconditional love and feel a strong responsibility to uplift humanity. They are natural healers and guides.",
        "careers": "Spiritual teacher, healer, humanitarian leader, counselor, artist, global activist.",
        "strengths": "Compassion, empathy, wisdom, healing energy, unconditional love.",
        "weaknesses": "Self-sacrifice, overwhelm from responsibility, neglect of self-care.",
        "love": "Deeply nurturing and selfless, but must avoid over-giving or attracting dependent partners.",
        "spiritual_path": "Guiding humanity through love, healing, and service.",
        "life_lessons": "To balance service to others with personal well-being, and to channel love constructively."
    },

    44: {
        "traits": "The Master Healer / Master Architect. They combine immense practicality with spiritual depth. They are powerful manifestors, builders of lasting systems, and often drawn to large-scale healing or structural transformation.",
        "careers": "Visionary entrepreneur, master healer, architect, systems builder, philanthropist, global organizer.",
        "strengths": "Practical wisdom, resilience, ability to manifest big visions, healing capacity.",
        "weaknesses": "Workaholism, extreme pressure, fear of failure, excessive self-criticism.",
        "love": "Protective and stable, but may prioritize mission over intimacy.",
        "spiritual_path": "To manifest healing and transformation on a global scale.",
        "life_lessons": "To balance massive responsibilities with joy and rest, and to trust their inner guidance."
    }
}


def reduce_number(num):
    while num > 9 and num not in [11, 22, 33, 44]:
        num = sum(int(digit) for digit in str(num))
    return num

def calculate_life_path(birthdate):
    full_sum = birthdate.year + birthdate.month + birthdate.day
    return reduce_number(full_sum)

def calculate_expression_number(name):
    name_sum = sum(pythagorean_map.get(letter, 0) for letter in name.upper() if letter.isalpha())
    return reduce_number(name_sum)

def calculate_soul_urge(name):
    vowel_sum = sum(pythagorean_map.get(letter, 0) for letter in name.upper() if letter in vowels)
    return reduce_number(vowel_sum)

def calculate_personality_number(name):
    consonant_sum = sum(pythagorean_map.get(letter, 0) for letter in name.upper() if letter not in vowels and letter.isalpha())
    return reduce_number(consonant_sum)


def generate_random_name():
    first_names = ["John", "Jane", "Michael", "Mary", "David", "Jennifer", "Chris", "Sarah"]
    last_names = ["Smith", "Jones", "Williams", "Brown", "Davis", "Miller", "Wilson", "Moore"]
    return f"{random.choice(first_names)} {random.choice(last_names)}"

def generate_random_birthdate():
    start_date = date(1950, 1, 1)
    end_date = date(2015, 12, 31)
    time_between_dates = end_date - start_date
    days_between_dates = time_between_dates.days
    random_number_of_days = random.randrange(days_between_dates)
    return start_date + timedelta(days=random_number_of_days)


def create_numerology_dataset(num_samples=1000):
    
    data = []
    
    for _ in range(num_samples):
        name = generate_random_name()
        birthdate = generate_random_birthdate()
        
        life_path = calculate_life_path(birthdate)
        expression = calculate_expression_number(name)
        soul_urge = calculate_soul_urge(name)
        personality = calculate_personality_number(name)
        
        
        main_interpretation = interpretations.get(life_path)
        
        if not main_interpretation:
            main_interpretation = interpretations.get(reduce_number(life_path))

        data.append({
            "name": name,
            "birthdate": birthdate,
            "LifePath": life_path,
            "Expression": expression,
            "SoulUrge": soul_urge,
            "Personality": personality,
            "PersonalityTrait": main_interpretation["traits"],
            "CareerPath": main_interpretation["careers"],
            "Strengths": main_interpretation["strengths"],
            "Weaknesses": main_interpretation["weaknesses"],
            "Love": main_interpretation["love"],
            "SpiritualPath": main_interpretation["spiritual_path"],
            "LifeLessons": main_interpretation["life_lessons"]
        })
        
    df = pd.DataFrame(data)
    return df


if __name__ == "__main__":
    print("Generating a synthetic numerology dataset...")
    numerology_df = create_numerology_dataset(num_samples=5000)
    
    numerology_df.to_csv("model-training/datasetcreation/numerology_dataset.csv", index=False)
    
    print("Dataset created successfully!")
    print(f"Saved to 'numerology_dataset.csv' with {len(numerology_df)} samples.")
    print("\nFirst 5 rows of the dataset:")
    print(numerology_df.head())

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional, Dict
import numpy as np
import pickle
import os
import google.generativeai as genai
from dotenv import load_dotenv
from fastapi.middleware.cors import CORSMiddleware

load_dotenv()

GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')
if not GEMINI_API_KEY:
    raise ValueError("GEMINI_API_KEY not found. Please set it in your .env file.")
genai.configure(api_key=GEMINI_API_KEY)

MODEL_DIR = "models_knn"  
TARGET_COLUMNS = ['CareerPath', 'Strengths', 'Weaknesses', 'Love', 'SpiritualPath', 'LifeLessons']

pythagorean_map = {
    'A': 1, 'J': 1, 'S': 1, 'B': 2, 'K': 2, 'T': 2, 'C': 3, 'L': 3, 'U': 3,
    'D': 4, 'M': 4, 'V': 4, 'E': 5, 'N': 5, 'W': 5, 'F': 6, 'O': 6, 'X': 6,
    'G': 7, 'P': 7, 'Y': 7, 'H': 8, 'Q': 8, 'Z': 8, 'I': 9, 'R': 9
}
vowels = "AEIOU"

def reduce_number(num):
    while num > 9 and num not in [11, 22, 33, 44]:
        num = sum(int(digit) for digit in str(num))
    return num

def calculate_life_path(birthdate_str):
    try:
        year, month, day = map(int, birthdate_str.split('-'))
        return reduce_number(year + month + day)
    except (ValueError, TypeError):
        return None

def calculate_expression_number(name):
    name_sum = sum(pythagorean_map.get(c, 0) for c in name.upper() if c.isalpha())
    return reduce_number(name_sum)

def calculate_soul_urge(name):
    vowel_sum = sum(pythagorean_map.get(c, 0) for c in name.upper() if c in vowels)
    return reduce_number(vowel_sum)

def calculate_personality_number(name):
    consonant_sum = sum(pythagorean_map.get(c, 0) for c in name.upper() if c.isalpha() and c not in vowels)
    return reduce_number(consonant_sum)


def load_models_and_encoders():
    """Loads all 6 models and 6 encoders from the specified directory."""
    models = {}
    encoders = {}
    print("--- Loading all numerology models and encoders ---")
    for column in TARGET_COLUMNS:
        model_path = os.path.join(MODEL_DIR, f"model_{column}.pkl")
        encoder_path = os.path.join(MODEL_DIR, f"encoder_{column}.pkl")

        if not os.path.exists(model_path) or not os.path.exists(encoder_path):
            raise FileNotFoundError(f"Model or encoder for '{column}' not found in '{MODEL_DIR}' directory.")
        
        with open(model_path, 'rb') as f:
            models[column] = pickle.load(f)
        with open(encoder_path, 'rb') as f:
            encoders[column] = pickle.load(f)
        print(f" Loaded '{column}' model and encoder.")
    
    return models, encoders

try:
    models, encoders = load_models_and_encoders()
    print("--- All files loaded successfully. API is ready. ---")
except Exception as e:
    raise RuntimeError(f"Fatal error during model loading: {e}")



app = FastAPI(
    title="Full Numerology Profile API",
    description="Predicts a full numerology profile (Career, Strengths, etc.) and generates a personal summary.",
    version="2.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class NumerologyInput(BaseModel):
    name: str
    birthdate: str  
    vehicle_no: Optional[str] = None
    phone_no: Optional[str] = None
    city_name: Optional[str] = None
    gender: Optional[str] = None
    employee_no: Optional[str] = None

async def get_gemini_summary(prompt: str) -> str:
    """Generates a summary using the Gemini API."""
    try:
        model = genai.GenerativeModel("gemini-1.5-flash")
        response = await model.generate_content_async(prompt)
        return response.text
    except Exception as e:
        print(f"Error generating content with Gemini: {e}")
        return "Failed to generate a summary due to an internal error."

@app.post("/predict_career_path")
async def predict_full_profile(input_data: NumerologyInput):
    """
    Calculates numerology numbers, predicts all 6 aspects, and returns a full profile.
    """
    life_path = calculate_life_path(input_data.birthdate)
    expression = calculate_expression_number(input_data.name)
    soul_urge = calculate_soul_urge(input_data.name)
    personality = calculate_personality_number(input_data.name)

    if life_path is None:
        raise HTTPException(status_code=400, detail="Invalid birthdate format. Please use 'YYYY-MM-DD'.")

    input_features = np.array([[life_path, expression, soul_urge, personality]])
    predictions = {}
    for column in TARGET_COLUMNS:
        model = models[column]
        encoder = encoders[column]
        
        pred_encoded = model.predict(input_features)
        pred_decoded = encoder.inverse_transform(pred_encoded)[0]
        predictions[column] = pred_decoded

    prompt = (
        "You are a helpful and insightful numerology assistant. "
        "Generate a concise, positive, and personalized summary (under 150 words) for a person based on the following numerological predictions and personal details. "
        "Synthesize the information to touch on their core personality, potential strengths, life challenges, and overall path. "
        "Here are the details:\n"
        f"- Name: {input_data.name}\n"
        f"- Birthdate: {input_data.birthdate}\n\n"
        "**Numerology Predictions:**\n"
    )
    for key, value in predictions.items():
        prompt += f"- {key}: {value}\n"
    
    prompt += "\n**Additional Context (use if provided):**\n"
    optional_details = {
        "Vehicle No": input_data.vehicle_no, "Phone No": input_data.phone_no,
        "City": input_data.city_name, "Gender": input_data.gender, "Employee No": input_data.employee_no
    }
    has_optional = False
    for key, value in optional_details.items():
        if value:
            prompt += f"- {key}: {value}\n"
            has_optional = True
    if not has_optional:
        prompt += "- None provided.\n"

    personal_summary = await get_gemini_summary(prompt)

    return {
        "name": input_data.name,
        "birthdate": input_data.birthdate,
        "numerology_numbers": {
            "life_path": int(life_path),
            "expression": int(expression),
            "soul_urge": int(soul_urge),
            "personality": int(personality),
        },
        "predictions": predictions,
        "personal_summary": personal_summary,
    }

@app.get('/health_check')
async def health_check():
    return {"status": "ok", "message": "Welcome to the Full Numerology Profile API!"}


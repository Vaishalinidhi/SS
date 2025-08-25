import pandas as pd
import numpy as np
import os
import pickle
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier # Changed import
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score


MODEL_DIR = "models_knn"
os.makedirs(MODEL_DIR, exist_ok=True)

try:
    df = pd.read_csv("model-training/datasetcreation/numerology_dataset.csv")
    print("Dataset loaded successfully.")
except FileNotFoundError:
    print("Error: 'numerology_dataset.csv' not found.")
    print("Please run your dataset creation script first and ensure the path is correct.")
    exit()

features = df[['LifePath', 'Expression', 'SoulUrge', 'Personality']]
target_columns = ['CareerPath', 'Strengths', 'Weaknesses', 'Love', 'SpiritualPath', 'LifeLessons']


print("\n--- Starting Model Training (Using K-Nearest Neighbors) ---")

for column in target_columns:
    print(f"\nTraining model for: '{column}'...")

    labels = df[column]
    label_encoder = LabelEncoder()
    encoded_labels = label_encoder.fit_transform(labels)

    X_train, X_test, y_train, y_test = train_test_split(
        features, encoded_labels, test_size=0.2, random_state=42, stratify=encoded_labels
    )


    model = KNeighborsClassifier(n_neighbors=5)
    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    print(f"✅ Model for '{column}' trained with Accuracy: {accuracy:.4f}")

    model_filename = os.path.join(MODEL_DIR, f"model_{column}.pkl")
    with open(model_filename, 'wb') as file:
        pickle.dump(model, file)

    encoder_filename = os.path.join(MODEL_DIR, f"encoder_{column}.pkl")
    with open(encoder_filename, 'wb') as file:
        pickle.dump(label_encoder, file)
        
print("\n--- All KNN models have been trained and saved successfully! ---")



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
    except ValueError:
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

def predict_full_numerology_profile(name, birthdate_str):
    """
    Calculates numerology numbers and uses the 6 saved KNN models to predict a full profile.
    """
    life_path = calculate_life_path(birthdate_str)
    expression = calculate_expression_number(name)
    soul_urge = calculate_soul_urge(name)
    personality = calculate_personality_number(name)

    if life_path is None:
        return {"error": "Invalid birthdate format. Please use 'YYYY-MM-DD'."}

    input_data = np.array([[life_path, expression, soul_urge, personality]])
    
    print("\n" + "="*50)
    print(f" Generating Full Numerology Profile For:")
    print(f"   Name: {name}")
    print(f"   Birthdate: {birthdate_str}")
    print(f"   Calculated Numbers (L,E,S,P): {input_data[0]}")
    print("="*50)

    predictions = {}
    
    for column in target_columns:
        with open(os.path.join(MODEL_DIR, f"model_{column}.pkl"), 'rb') as file:
            model = pickle.load(file)
        with open(os.path.join(MODEL_DIR, f"encoder_{column}.pkl"), 'rb') as file:
            label_encoder = pickle.load(file)
        
        predicted_encoded_label = model.predict(input_data)
        predicted_text = label_encoder.inverse_transform(predicted_encoded_label)
        
        predictions[column] = predicted_text[0]

    return predictions


if __name__ == "__main__":
    profile1 = predict_full_numerology_profile("Srujan Rai", "2003-02-22")
    if "error" not in profile1:
        for aspect, prediction in profile1.items():
            print(f" {aspect}: {prediction}")

    # Example 2
    profile2 = predict_full_numerology_profile("Michael Wilson", "1985-05-18")
    if "error" not in profile2:
        for aspect, prediction in profile2.items():
            print(f" {aspect}: {prediction}")
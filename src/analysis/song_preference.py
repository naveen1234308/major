import os
import json
import numpy as np
from langdetect import detect
from collections import Counter
import matplotlib.pyplot as plt
import librosa
from tensorflow import keras

# Load the genre classification model
model_path = "models/genre_classifier/genre_classifier.h5"
try:
    genre_classifier = keras.models.load_model(model_path, compile=False)
    print(f"Model loaded successfully from {model_path}")
except Exception as e:
    print(f"Error loading model from {model_path}: {e}")
    genre_classifier = None  # Prevent crashes later

# Function to detect language from transcriptions
def detect_language_from_text(text):
    try:
        lang = detect(text)
        if lang == 'en':
            return 'English'
        elif lang == 'te':
            return 'Telugu'
        else:
            return 'Unknown'
    except:
        return 'Unknown'

# Function to extract audio features (MFCC + tempo)
def extract_audio_features(input_file):
    y, sr = librosa.load(input_file, sr=None)

    # Extract MFCC (13 coefficients for compatibility with model)
    mfcc = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=13)
    mfcc_mean = np.mean(mfcc, axis=1)

    # Extract tempo
    onset_env = librosa.onset.onset_strength(y=y, sr=sr)
    tempo, _ = librosa.beat.beat_track(onset_envelope=onset_env, sr=sr)
    tempo_feature = np.array([tempo])

    return mfcc_mean, tempo_feature

# Function to classify genre
def classify_genre(input_file):
    if genre_classifier is None:
        return "Unknown"

    mfcc_mean, tempo_feature = extract_audio_features(input_file)
    features = np.concatenate([mfcc_mean, tempo_feature], axis=0)
    features = np.expand_dims(features, axis=0)  # Add batch dimension

    genre_prediction = genre_classifier.predict(features)
    genre = int(np.argmax(genre_prediction, axis=1)[0])  # Assuming integer genre labels

    return genre

# Function to classify era and age group
def classify_era_and_age_group(input_file):
    mfcc_mean, tempo = extract_audio_features(input_file)

    if tempo < 100:
        era = "Classic"
        age_group = "48+"
    elif tempo < 130:
        era = "Moderate"
        age_group = "28-48"
    else:
        era = "Modern"
        age_group = "18-28"

    return era, age_group

# Analyze audio files in a folder
def analyze_audio_files(input_folder, transcription_folder, output_file, visual_output_folder):
    results = []

    print(f"Input folder contents: {os.listdir(input_folder)}")
    print(f"Transcription folder contents: {os.listdir(transcription_folder)}")

    for audio_file in os.listdir(input_folder):
        input_path = os.path.join(input_folder, audio_file)
        transcription_path = os.path.join(transcription_folder, os.path.splitext(audio_file)[0] + ".txt")

        if os.path.isfile(input_path) and audio_file.endswith(".wav") and os.path.isfile(transcription_path):
            try:
                print(f"Processing file: {audio_file}")

                # Load transcription
                with open(transcription_path, "r", encoding="utf-8") as f:
                    transcript = f.read().strip()

                if not transcript:
                    print(f"Transcription is empty for {audio_file}. Skipping.")
                    continue

                # Detect language
                language = detect_language_from_text(transcript)

                # Extract audio features
                mfcc_mean, tempo_feature = extract_audio_features(input_path)

                # Classify genre
                try:
                    genre = classify_genre(input_path)
                except Exception as e:
                    print(f"Genre classification failed for {audio_file}: {e}")
                    genre = "Unknown"

                # Classify era and age group
                era, age_group = classify_era_and_age_group(input_path)

                result = {
                    "file": audio_file,
                    "language": language,
                    "genre": genre,
                    "era": era,
                    "age_group": age_group
                }

                print(f"Appending result: {result}")
                results.append(result)

            except Exception as e:
                print(f"Error processing {audio_file}: {e}")
        else:
            print(f"File {audio_file} is missing or invalid.")

    print(f"Final results list before saving: {results}")

    if results:
        os.makedirs(os.path.dirname(output_file), exist_ok=True)
        try:
            with open(output_file, "w", encoding="utf-8") as f:
                json.dump(results, f, indent=4)
            print(f"Results saved to {output_file}")
        except Exception as e:
            print(f"Error saving results to {output_file}: {e}")
    else:
        print("No valid results to save.")

    return results  # Return results for visualization

# Visualize preferences
def visualize_preferences(results, visual_output_folder):
    os.makedirs(visual_output_folder, exist_ok=True)

    # Pie chart for language preferences
    language_counts = Counter([r["language"] for r in results])
    if language_counts:
        labels, sizes = zip(*language_counts.items())
        plt.figure(figsize=(8, 6))
        plt.pie(sizes, labels=labels, autopct="%1.1f%%", startangle=140)
        plt.title("Audio Files by Language")
        plt.savefig(os.path.join(visual_output_folder, "language_distribution.png"))
        plt.show()
    else:
        print("No data available for language distribution.")

    # Bar chart for genre preferences
    genre_counts = Counter([r["genre"] for r in results])
    if genre_counts:
        genres, counts = zip(*genre_counts.items())
        plt.figure(figsize=(8, 6))
        plt.bar(genres, counts, color="blue")
        plt.xlabel("Genre")
        plt.ylabel("Count")
        plt.title("Audio Files by Genre")
        plt.tight_layout()
        plt.savefig(os.path.join(visual_output_folder, "genre_distribution.png"))
        plt.show()
    else:
        print("No data available for genre distribution.")

if __name__ == "__main__":
    input_folder = "data/preprocessed_audio"
    transcription_folder = "data/transcriptions"
    output_file = "data/song_analysis/song_preferences.json"
    visual_output_folder = "data/song_analysis/visuals"

    results = analyze_audio_files(input_folder, transcription_folder, output_file, visual_output_folder)
    if results:
        visualize_preferences(results, visual_output_folder)

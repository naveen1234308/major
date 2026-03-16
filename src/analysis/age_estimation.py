import os
import librosa
import numpy as np
import joblib
import json
import matplotlib.pyplot as plt
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score


def train_age_model(training_data_path, model_save_path):
    """
    Train an age estimation model using synthetic or provided data and display accuracy metrics.
    """
    # Example synthetic training data (replace with actual feature extraction logic)
    X = np.random.rand(100, 20)  # Replace with actual audio features
    y = np.random.randint(10, 70, size=100)  # Replace with actual ages

    # Split data into training an
    # d testing sets
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # Train the model
    model = RandomForestRegressor(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)

    # Evaluate the model
    y_pred = model.predict(X_test)
    mse = mean_squared_error(y_test, y_pred)
    mae = mean_absolute_error(y_test, y_pred)
    r2 = r2_score(y_test, y_pred)

    print(f"Model trained successfully.\nMSE: {mse:.2f}, MAE: {mae:.2f}, R²: {r2:.2f}")

    # Visualize predictions
    plt.figure(figsize=(10, 6))
    plt.scatter(y_test, y_pred, color="blue", label="Predicted vs Actual")
    plt.plot([min(y_test), max(y_test)], [min(y_test), max(y_test)], color="red", linestyle="--", label="Perfect Prediction")
    plt.xlabel("Actual Age")
    plt.ylabel("Predicted Age")
    plt.title("Actual vs Predicted Ages")
    plt.legend()
    plt.grid()
    plt.show()

    # Ensure the directory for the model path exists
    os.makedirs(os.path.dirname(model_save_path), exist_ok=True)

    # Save the trained model
    joblib.dump(model, model_save_path)
    print(f"Model saved at {model_save_path}")


def extract_audio_features(file_path):
    """
    Extract audio features (e.g., MFCCs) for age estimation.
    """
    y, sr = librosa.load(file_path, sr=None)
    mfccs = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=20)
    return np.mean(mfccs.T, axis=0)


def estimate_age(input_folder, model_path, output_file):
    """
    Estimate age for audio files in the input folder using the trained model.
    """
    if not os.path.exists(model_path):
        print("Model file not found. Please train the model first.")
        return

    # Load the model
    model = joblib.load(model_path)

    results = []

    # Ensure the output directory exists
    os.makedirs(os.path.dirname(output_file), exist_ok=True)

    for audio_file in os.listdir(input_folder):
        file_path = os.path.join(input_folder, audio_file)
        if os.path.isfile(file_path) and audio_file.endswith(".wav"):
            try:
                # Extract features
                features = extract_audio_features(file_path)

                # Predict age
                predicted_age = model.predict([features])[0]
                results.append({"file": audio_file, "predicted_age": predicted_age})
                print(f"Processed {audio_file}: Predicted Age = {predicted_age}")
            except Exception as e:
                print(f"Error processing {audio_file}: {e}")

    # Save results to JSON
    output_file_path = os.path.join(output_file, "age_results.json")
    with open(output_file_path, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=4)
        print(f"Results saved to {output_file_path}")


if __name__ == "__main__":
    # Paths
    training_data_path = "data/training_data"  # Replace with actual training data directory
    model_save_path = r"D:\PRASAD\Project for money\speech-processing-project\models\age_estimation\age_model.pkl"
    input_audio_folder = r"D:\PRASAD\Project for money\speech-processing-project\data\preprocessed_audio"
    output_json_folder = r"D:\PRASAD\Project for money\speech-processing-project\data\age_estimation"

    # Train model (only needs to be done once)
    if not os.path.exists(model_save_path):
        print("Training model...")
        train_age_model(training_data_path, model_save_path)

    # Estimate age
    print("Estimating age...")
    estimate_age(input_audio_folder, model_save_path, output_json_folder)

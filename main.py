import sys
import os
import shutil
import json
# Add the 'src' directory to the Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), 'src')))

# Now import the modules
from data_pipeline.segmented_audio import segment_audio
from data_pipeline.preprocess_audio import preprocess_audio
from data_pipeline.audio_to_text import audio_to_text
from analysis.inappropriate_talk import detect_inappropriate_talk
from analysis.age_estimation import train_age_model, estimate_age
from analysis.song_preference import analyze_audio_files, visualize_preferences
from visualization.generate_charts import (
    plot_content_classification,
    plot_age_estimation,
    plot_song_preferences,
    plot_model_evaluation,
    plot_processing_summary,
)
from visualization.generate_dashboard import generate_dashboard

def clear_previous_data(paths):
    """
    Clears the content of the specified paths.
    """
    for path in paths:
        if os.path.exists(path):
            print(f"Clearing: {path}")
            shutil.rmtree(path)
        os.makedirs(path, exist_ok=True)
    print("Previous data cleared.")

def main():
    # Define paths
    raw_audio_folder = "data/raw_audio"
    segmented_audio_folder = "data/segmented_audio"
    preprocessed_audio_folder = "data/preprocessed_audio"
    transcriptions_folder = "data/transcriptions"
    inappropriate_talk_results_file = "data/flagged_content/inappropriate_talk_results.json"
    age_model_path = "models/age_estimation/age_model.pkl"
    age_estimation_output_folder = "data/age_estimation"
    song_analysis_output_file = "data/song_analysis/song_preferences.json"
    song_analysis_visuals_folder = "data/song_analysis/visuals"
    chart_output_folder = "output/charts"

    # Clear previous data
    print("\n[STEP 0] Clearing previous data...")
    paths_to_clear = [
        segmented_audio_folder,
        preprocessed_audio_folder,
        transcriptions_folder,
        "data/flagged_content",
        age_estimation_output_folder,
        "data/song_analysis",
        chart_output_folder,
    ]
    clear_previous_data(paths_to_clear)

    # Step 1: Segment Audio Files
    print("\n[STEP 1] Segmenting audio files...")
    segment_audio(raw_audio_folder, segmented_audio_folder)

    # Step 2: Preprocess Audio Files
    print("\n[STEP 2] Preprocessing audio files...")
    for audio_file in os.listdir(segmented_audio_folder):
        input_path = os.path.join(segmented_audio_folder, audio_file)
        output_path = os.path.join(preprocessed_audio_folder, audio_file)
        preprocess_audio(input_path, output_path)

    # Step 3: Transcribe Audio to Text
    print("\n[STEP 3] Transcribing audio to text...")
    audio_to_text(preprocessed_audio_folder, transcriptions_folder)

    # Step 4: Detect Inappropriate Content
    print("\n[STEP 4] Detecting inappropriate content in transcriptions...")
    detect_inappropriate_talk(transcriptions_folder, inappropriate_talk_results_file)

    # Step 5: Age Estimation
    print("\n[STEP 5] Estimating ages from audio files...")
    if not os.path.exists(age_model_path):
        print("Training age estimation model...")
        training_data_path = "data/training_data"  # Update this path if necessary
        train_age_model(training_data_path, age_model_path)
    estimate_age(preprocessed_audio_folder, age_model_path, age_estimation_output_folder)

    # Step 6: Analyze Song Preferences
    print("\n[STEP 6] Analyzing song preferences...")
    analyze_audio_files(preprocessed_audio_folder, transcriptions_folder, song_analysis_output_file, song_analysis_visuals_folder)

    # Visualize Song Preferences
    print("\n[STEP 7] Visualizing song preferences...")
    with open(song_analysis_output_file, "r", encoding="utf-8") as f:
        results = json.load(f)
    visualize_preferences(results, song_analysis_visuals_folder)

    # Step 8: Generate Charts
    print("\n[STEP 8] Generating charts...")
    plot_content_classification()
    plot_age_estimation()
    plot_song_preferences()
    plot_model_evaluation()
    plot_processing_summary()

    # Step 9: Generate Dashboard
    print("\n[STEP 9] Generating dashboard...")
    output_dashboard_path = "output/dashboard.html"
    generate_dashboard(output_dashboard_path)  # Call the generate_dashboard function to generate the dashboard


if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    main()

import os
import json
from transformers import pipeline
import re
os.environ["TF_USE_LEGACY_KERAS"] = "1"

def preprocess_text(text):
    """Preprocess text: lowercase, remove special characters, and strip whitespace."""
    text = text.lower()
    text = re.sub(r"[^\w\s]", "", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text

def detect_inappropriate_talk(transcriptions_folder, output_file, model_name="cardiffnlp/twitter-roberta-base-offensive", threshold=0.1):
    """Detect inappropriate content in text files."""
    try:
        classifier = pipeline("text-classification", framework="pt", model=model_name, tokenizer=model_name)
    except Exception as e:
        print(f"Error loading model: {e}")
        return

    log_details = []  # Store detailed logs for all files

    for file in os.listdir(transcriptions_folder):
        if file.endswith(".txt"):
            file_path = os.path.join(transcriptions_folder, file)
            with open(file_path, "r", encoding="utf-8") as f:
                text = preprocess_text(f.read())
                print(f"Processing file: {file}")
                print(f"Content: {text}")

                try:
                    result = classifier(text)[0]
                    print(f"Model output: {result}")

                    # Add detailed processing log
                    log_details.append({
                        "file": file,
                        "content": text,
                        "model_output": {
                            "label": result["label"],
                            "score": result["score"]
                        }
                    })
                except Exception as e:
                    print(f"Error processing file {file}: {e}")

    # Debug: Print full log details
    print(f"Full Log Details: {json.dumps(log_details, indent=4)}")

    # Save log details to JSON
    os.makedirs(os.path.dirname(output_file), exist_ok=True)
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(log_details, f, indent=4)
    print(f"Detailed processing log saved to {output_file}")

if __name__ == '__main__':
    transcriptions_folder = r"D:\PRASAD\Project for money\speech-processing-project\data\transcriptions"
    output_file = r"D:\PRASAD\Project for money\speech-processing-project\data\flagged_content\inappropriate_talk_results.json"
    detect_inappropriate_talk(transcriptions_folder, output_file, model_name="cardiffnlp/twitter-roberta-base-offensive", threshold=0.1)

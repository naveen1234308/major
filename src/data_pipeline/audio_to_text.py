import os
import torch
import librosa
from transformers import WhisperForConditionalGeneration, WhisperProcessor

def audio_to_text(input_folder, output_folder):
    """
    Detects the language of audio files and applies appropriate processing:
    - Telugu audio: Translates to English.
    - English audio: Transcribes the text.
    """
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    print("Loading Whisper model...")
    model_name = "openai/whisper-large-v2"

    # Load Whisper model and processor
    model = WhisperForConditionalGeneration.from_pretrained(model_name)
    processor = WhisperProcessor.from_pretrained(model_name)

    for audio_file in os.listdir(input_folder):
        input_path = os.path.join(input_folder, audio_file)
        if os.path.isfile(input_path) and audio_file.endswith(".wav"):
            try:
                print(f"Processing {audio_file}...")

                # Load audio
                waveform, sampling_rate = librosa.load(input_path, sr=16000)

                # Preprocess audio
                inputs = processor(waveform, sampling_rate=sampling_rate, return_tensors="pt")

                # Perform transcription with language detection
                generated_ids = model.generate(inputs["input_features"])
                result = processor.batch_decode(generated_ids, skip_special_tokens=True)[0]

                # Extract language from the processor metadata
                detected_language = processor.tokenizer.decode(generated_ids[0][:2], skip_special_tokens=True)
                print(f"Detected language: {detected_language}")

                # Translate or transcribe based on detected language
                task = "transcribe" if detected_language == "en" else "translate"
                print(f"Processing with task: {task}")

                generated_ids = model.generate(inputs["input_features"], task=task)
                result = processor.batch_decode(generated_ids, skip_special_tokens=True)[0]

                # Save transcription or translation to a file
                output_path = os.path.join(output_folder, os.path.splitext(audio_file)[0] + ".txt")
                with open(output_path, "w", encoding="utf-8") as f:
                    f.write(result)

                print(f"Result saved to {output_path}")
            except Exception as e:
                print(f"Error processing {audio_file}: {e}")

if __name__ == "__main__":
    input_folder = "data/preprocessed_audio"  # Folder with preprocessed .wav files
    output_folder = "data/transcriptions"  # Folder to save transcriptions

    # Check if GPU is available for faster processing
    if torch.cuda.is_available():
        print("CUDA is available. Running on GPU...")
        device = "cuda"
    else:
        print("CUDA is not available. Running on CPU...")
        device = "cpu"

    audio_to_text(input_folder, output_folder)

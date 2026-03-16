import os
import librosa
import soundfile as sf
from pydub import AudioSegment
from pydub.effects import normalize, compress_dynamic_range

# Input and Output folders
input_dir = r"D:\PRASAD\Project for money\speech-processing-project\data\segmented_audio"
output_dir = "data/preprocessed_audio"
os.makedirs(output_dir, exist_ok=True)

def reduce_noise(audio, sr):
    """
    Reduce background noise using spectral gating.
    """
    import noisereduce as nr
    return nr.reduce_noise(y=audio, sr=sr)

def preprocess_audio(input_path, output_path):
    """
    Preprocess an audio file: noise reduction, speech enhancement, and compression.
    """
    try:
        # Load audio
        print(f"Processing: {input_path}")
        audio, sr = librosa.load(input_path, sr=None)

        # Noise Reduction
        denoised_audio = reduce_noise(audio, sr)

        # Save intermediate as WAV for further processing with pydub
        temp_wav_path = "temp.wav"
        sf.write(temp_wav_path, denoised_audio, sr)

        # Load denoised audio with pydub
        audio_segment = AudioSegment.from_file(temp_wav_path)

        # Normalize audio
        normalized_audio = normalize(audio_segment)

        # Apply dynamic range compression
        compressed_audio = compress_dynamic_range(normalized_audio)

        # Export the processed audio
        compressed_audio.export(output_path, format="wav")
        print(f"Preprocessed file saved to: {output_path}")

        # Clean up temp files
        if os.path.exists(temp_wav_path):
            os.remove(temp_wav_path)

    except Exception as e:
        print(f"Error processing {input_path}: {e}")

# Process all audio files in the input directory
for file in os.listdir(input_dir):
    if file.endswith(".wav"):
        input_path = os.path.join(input_dir, file)
        output_path = os.path.join(output_dir, file)
        preprocess_audio(input_path, output_path)     
import os
from pydub import AudioSegment
from pydub.utils import make_chunks

def segment_audio(input_folder, output_folder, chunk_length_ms=30000):
    # Ensure the output folder exists
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    print(f"Processing files from input folder: {input_folder}")
    for audio_file in os.listdir(input_folder):
        input_path = os.path.join(input_folder, audio_file)
        if os.path.isfile(input_path) and audio_file.endswith(".mp3"):
            try:
                # Load MP3 file
                audio = AudioSegment.from_mp3(input_path)
                print(f"Loaded MP3 file: {audio_file}")

                # Segment MP3 into chunks
                chunks = make_chunks(audio, chunk_length_ms)
                for i, chunk in enumerate(chunks):
                    chunk_name = f"{os.path.splitext(audio_file)[0]}_chunk{i+1}.wav"
                    chunk_path = os.path.join(output_folder, chunk_name)
                    chunk.export(chunk_path, format="wav")
                    print(f"Segmented chunk: {chunk_path}")

            except Exception as e:
                print(f"Error processing {audio_file}: {e}")
        else:
            print(f"Skipping file: {audio_file} (not an MP3)")

if __name__ == "__main__":
    segment_audio("data/raw_audio", "data/segmented_audio")
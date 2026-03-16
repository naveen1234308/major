from docx import Document

# Create a new document
doc = Document()

# Title
doc.add_heading("Speech Processing Project Report", level=1)

# Abstract Section
doc.add_heading("Abstract", level=2)
doc.add_paragraph(
    "This report provides a comprehensive overview of the Speech Processing Project, "
    "which focuses on analyzing audio data for various purposes such as noise reduction, "
    "speech-to-text conversion, detecting inappropriate content, song preference analysis, "
    "and age estimation from audio files. The project leverages state-of-the-art pre-trained "
    "models and innovative techniques to extract meaningful insights from audio data."
)

# Table of Contents
doc.add_heading("Table of Contents", level=2)
doc.add_paragraph("1. Introduction\n2. Objectives\n3. Methodology\n4. Modules\n5. Results\n6. Conclusion\n7. References")

# Introduction Section
doc.add_heading("1. Introduction", level=2)
doc.add_paragraph(
    "The Speech Processing Project aims to develop a pipeline for analyzing audio data "
    "through preprocessing, transcription, content analysis, and generating insights. "
    "By utilizing advanced machine learning models, the project ensures efficient and "
    "accurate processing of audio files."
)

# Objectives Section
doc.add_heading("2. Objectives", level=2)
doc.add_paragraph("1. Develop a robust pipeline for audio data preprocessing.\n"
                  "2. Implement transcription using state-of-the-art models.\n"
                  "3. Detect inappropriate content in text transcriptions.\n"
                  "4. Analyze song preferences and associate them with age groups.\n"
                  "5. Estimate the age range of speakers based on audio features.")

# Methodology Section
doc.add_heading("3. Methodology", level=2)
doc.add_paragraph(
    "The methodology comprises the following steps:\n"
    "1. Segmenting and preprocessing raw audio files to improve quality.\n"
    "2. Converting audio files to text using the Whisper model.\n"
    "3. Detecting inappropriate content using a text classification model.\n"
    "4. Analyzing song preferences with audio classification.\n"
    "5. Estimating the age range using machine learning models."
)

# Modules Section
doc.add_heading("4. Modules", level=2)

doc.add_heading("4.1 Audio Preprocessing", level=3)
doc.add_paragraph(
    "This module processes raw audio files by segmenting them into smaller chunks, "
    "reducing noise, and applying normalization and compression."
)

doc.add_heading("4.2 Speech-to-Text Conversion", level=3)
doc.add_paragraph(
    "Using the Whisper model, audio files are transcribed into text, supporting multiple languages."
)

doc.add_heading("4.3 Inappropriate Content Detection", level=3)
doc.add_paragraph(
    "A pre-trained text classification model detects and flags inappropriate content in transcriptions."
)

doc.add_heading("4.4 Song Preference Analysis", level=3)
doc.add_paragraph(
    "Analyzes audio files to determine the era and type of song and associates preferences with age groups."
)

doc.add_heading("4.5 Age Estimation", level=3)
doc.add_paragraph(
    "Estimates the age of speakers using machine learning techniques and audio feature extraction."
)

# Results Section
doc.add_heading("5. Results", level=2)
doc.add_paragraph(
    "The project successfully processes audio files to generate insights. Example results include:\n"
    "- Accurate transcription of audio files.\n"
    "- Detection of inappropriate content with confidence scores.\n"
    "- Classification of songs by era and association with age groups.\n"
    "- Age estimation from audio features."
)

# Conclusion Section
doc.add_heading("6. Conclusion", level=2)
doc.add_paragraph(
    "The Speech Processing Project demonstrates the potential of machine learning "
    "in audio analysis. By integrating various models and techniques, it provides "
    "a comprehensive solution for processing and analyzing audio data."
)

# References Section
doc.add_heading("7. References", level=2)
doc.add_paragraph(
    "- Hugging Face Transformers Library\n"
    "- Librosa Library for Audio Analysis\n"
    "- OpenAI Whisper Model Documentation\n"
    "- Research Papers on Age Estimation and Audio Classification"
)

# Save the document
file_path = r"C:\Users\mouni\OneDrive\Desktop\speech-processing-project\data\project_report.docx"
doc.save(file_path)

print(f"Report saved successfully at: {file_path}")

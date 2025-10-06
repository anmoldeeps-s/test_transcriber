import speech_recognition as sr
from pydub import AudioSegment
import os

# --- Configuration ---
# 1. Path to your MP3 file
# AUDIO_FILE_PATH = "C:\\Users\\anm\\Downloads\\OUTBOUNDSAMPLE_02.mp3"
AUDIO_FILE_PATH = r"C:\Users\anmoldeep.Singh\Anm\Python\code1\OUTBOUNDSAMPLE_02.mp3"

# 2. Temporary file name for WAV conversion (needed by some transcribers)
WAV_TEMP_FILE : str = "temp_audio.wav"

def transcribe_mp3(mp3_path:str):
    """
    Transcribes an MP3 file using pydub for conversion and the 
    Google Web Speech API via SpeechRecognition.
    """
     # Add detailed logging of file properties
    print(f"\nDEBUG INFO:")
    print(f"File absolute path: {os.path.abspath(mp3_path)}")
    print(f"File size: {os.path.getsize(mp3_path) if os.path.exists(mp3_path) else 'N/A'} bytes")
    
    print("Starting transcription process...")

    try:
        # Step 1: Convert MP3 to WAV
        print(f"Converting '{mp3_path}' to '{WAV_TEMP_FILE}'...")
        audio = AudioSegment.from_mp3(mp3_path)
        audio.export(WAV_TEMP_FILE, format="wav")
        print("Conversion complete.")
        
        # Step 2: Initialize the Recognizer
        r = sr.Recognizer()
        
        # Step 3: Load the converted audio file
        with sr.AudioFile(WAV_TEMP_FILE) as source:
            print("Reading audio data...")
            audio_data = r.record(source)  # read the entire audio file
            
            # Step 4: Transcribe using the Google Web Speech API
            print("Transcribing audio (using Google Web Speech API)...")
            text = r.recognize_google(audio_data)
            
            return text

    except sr.UnknownValueError:
        return "Google Speech Recognition could not understand audio."
    except sr.RequestError as e:
        return f"Could not request results from Google Speech Recognition service; {e}"
    except FileNotFoundError:
        return f"Error: Could not find the audio file at '{mp3_path}'. Please check the path."
    except Exception as e:
        return f"An unexpected error occurred: {e}"
    finally:
        # Step 5: Clean up the temporary WAV file
        if os.path.exists(WAV_TEMP_FILE):
            os.remove(WAV_TEMP_FILE)
            print(f"Cleaned up temporary file: {WAV_TEMP_FILE}")
            


            # Check if the audio file is accessible before transcription
try:
    with open(AUDIO_FILE_PATH, 'rb') as f:
        print("File is readable")
except PermissionError:
    print("Permission denied")
except FileNotFoundError:
    print("File truly not found")
# --- Execution ---
transcribed_text = transcribe_mp3(AUDIO_FILE_PATH)
print("\n--- Transcription Result ---")
print(transcribed_text)
print("----------------------------")
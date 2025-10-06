# from openai import OpenAI

# YOUR_API_KEY = "sk-proj-c-1qjegz8gzfvb3gk01hx36a5ld-1bb5wube7i3nylb13xxseazfmfdhtwiokvh5unqzcjqvtut3blbkfjjecxhsvlxxnol99fage5ltj_dobb7zvv-kmgc30e1ysgja4toitbmqtn2thufdenpoey5ujceA"
# client = OpenAI(api_key=YOUR_API_KEY)

# audio_file = open("C:\\Users\\anmoldeep.Singh\\Desktop\\OUTBOUNDSAMPLE_02.mp3", "rb")
# transcript = client.audio.transcriptions.create(
#   model="gpt-4o-transcribe",
#   file=audio_file,
#   language="en" 
# )
# print(transcript)
# print(transcript.text)

from openai import OpenAI
import os

# --- Configuration ---
AUDIO_FILE_PATH = "OUTBOUNDSAMPLE_02.mp3"
def transcribe_with_whisper(mp3_path):
    """
    Transcribes an audio file using the OpenAI Whisper API.
    Requires the OPENAI_API_KEY environment variable to be set.
    """
    try:
        # Client automatically uses the OPENAI_API_KEY environment variable
        client = OpenAI(api_key="sk-proj-c-1qjegz8gzfvb3gk01hx36a5ld-1bb5wube7i3nylb13xxseazfmfdhtwiokvh5unqzcjqvtut3blbkfjjecxhsvlxxnol99fage5ltj_dobb7zvv-kmgc30e1ysgja4toitbmqtn2thufdenpoey5ujceA") 
        
        print("Uploading file and requesting transcription via Whisper API...")
        
        # Step 1: Open the audio file in binary read mode
        with open(mp3_path, "rb") as audio_file:
            
            # Step 2: Call the transcription endpoint
            # 'whisper-1' is the model name for the API
            transcript = client.audio.transcriptions.create(
                model="whisper-1", 
                file=audio_file,
                # Set the language for better accuracy if you know it (e.g., 'en' for English)
                language="en" 
            )
            
            # The result object contains the transcribed text
            return transcript.text

    except Exception as e:
        # Check if the API key is missing or invalid
        if "AuthenticationError" in str(e):
             return "Error: OpenAI API key is missing or invalid. Please set the OPENAI_API_KEY environment variable."
        else:
             return f"An unexpected error occurred: {e}"

# --- Execution ---


# Check if the audio file is accessible before transcription
try:
    with open(AUDIO_FILE_PATH, 'rb') as f:
        print("File is readable")
except PermissionError:
    print("Permission denied")
except FileNotFoundError:
    print("File truly not found")


transcribed_text = transcribe_with_whisper(AUDIO_FILE_PATH)
print("\n--- Transcription Result (Whisper) ---")
print(transcribed_text)
print("--------------------------------------")
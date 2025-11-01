#first go search to Eleven labs sign . it is a AI which convert text to audio(after sign click on account here get our api key)
#2nd go to search Elevenlabs text to  speech python ,go to stream somting website scrool down see the package install,copyn and install in terminal
#pip install elevenlabs
#copy this from the website

import os
import uuid
from dotenv import load_dotenv
from elevenlabs import VoiceSettings
from elevenlabs.client import ElevenLabs
from config import ELEVENLABS_API_KEY

load_dotenv()

# ELEVENLABS_API_KEY = "sk_f80d3aa9af5780d9c157fda83b861e921fc3b526bd7bd54d"
elevenlabs = ElevenLabs(
    api_key=ELEVENLABS_API_KEY,
)


def text_to_speech_file(text: str,folder: str) -> str:
    # Calling the text_to_speech conversion API with detailed parameters
    response = elevenlabs.text_to_speech.convert(
        voice_id="pNInz6obpgDQGcFmaJgB", # Adam pre-made voice
        output_format="mp3_22050_32",
        text=text,
        model_id="eleven_turbo_v2_5", # use the turbo model for low latency
        # Optional voice settings that allow you to customize the output
        voice_settings=VoiceSettings(
            stability=0.0,
            similarity_boost=1.0,
            style=0.0,
            use_speaker_boost=True,
            speed=1.0,
        ),
    )

    # uncomment the line below to play the audio back
    # play(response)

    # Generating a unique file name for the output MP3 file
    save_file_path = os.path.join(f"user_uploads/{folder}","audio.mp3")

    # Writing the audio to a file
    with open(save_file_path, "wb") as f:
        for chunk in response:
            if chunk:
                f.write(chunk)

    print(f"{save_file_path}: A new audio file was saved successfully!")

    # Return the path of the saved audio file
    return save_file_path

#text_to_speech_file('Thank you sir for give me a life in this world','ac1a412b-6b77-11f0-b342-e3afbcbb620a')
from google import genai
from dotenv import load_dotenv
import os,io
from gtts import gTTS


#loading the environment variable
load_dotenv()

my_api_key = os.getenv("GEMINI_API_KEY")

#initializing a clint
clint = genai.Client(api_key=my_api_key)


#note generator 
def note_generator(images):
    prompt = """Summarize the picture in note format at max 100 words, 
    make sure to add necessary markdown to differentiate different sections"""
    response = clint.models.generate_content(
        model="gemini-3-flash-preview",
        contents=[images,prompt]
    )
    return response.text


def audio_transcription(text):

    speech = gTTS(text,lang='en',slow=False)
    audio_buffer = io.BytesIO()
    speech.write_to_fp(audio_buffer)

    return audio_buffer

def quiz_generator(images,difficulity):
    prompt = f"Generate 3 quize based on {difficulity}.make sure to add markdown to differentiate the options.add currect ans after the quize"

    response = clint.models.generate_content(
        model = "gemini-3-flash-preview",
        contents = [images,prompt]
    )

    return response.text
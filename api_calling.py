from google import genai
from dotenv import load_dotenv
import os, io, re
from gtts import gTTS
#loading the env variable
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

#init a client
client = genai.Client(api_key=api_key)


#note generate
def note_generator(images):

    prompt = """
    Summarize the picture in a structured note format (maximum 150 words).
    Make the note visually appealing and easy for the user to understand.
    """
    response = client.models.generate_content(
        model = "gemini-3-flash-preview",
        contents=[prompt, *images]
    )

    return response.text


#cleaning text
def clean_text(text):
    # remove markdown headers ###
    text = re.sub(r'#+\s*', '', text)

    # remove bold/italic markers **
    text = text.replace("**", "")

    # remove bullet symbols
    text = text.replace("*", "")

    # remove extra symbols if needed
    text = text.replace("#", "")

    return text


#audio gen
def audio_generator(text):
    speech = gTTS(text,lang="en", slow=False)


    audio_buf = io.BytesIO()

    speech.write_to_fp(audio_buf)
    audio_buf.seek(0)

    return audio_buf

#quiz
def quiz_generator(image, difficulty):
    prompt =f"Generate 3 quizes based on the {difficulty} make sure to add markdown to differentiate the options.Also provide the correct answer at the end of the questions"
    
    response = client.models.generate_content(
        model = "gemini-3-flash-preview",
        contents=[prompt, image]
    )

    return response.text
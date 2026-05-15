# Requiere: pip install SpeechRecognition pyaudio google-generativeai
from dotenv import load_dotenv
import os
import speech_recognition as sr
from google import generativeai as genai

load_dotenv()
API_KEY = os.getenv("API_KEY")

genai.configure(API_KEY)

def escuchar_voz():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Di algo...")
        try:
            audio = recognizer.listen(source, timeout=5)
            texto = recognizer.recognize_google(audio, language="es-ES")
            return texto
        except sr.WaitTimeoutError:
            return "No se detectó ninguna voz"
        except sr.UnknownValueError:
            return "No se entendió el audio"
        except sr.RequestError:
            return "Error con el servicio de reconocimiento"
        except Exception as e:
            return f"Error: {str(e)}"

def generar_respuesta(texto_usuario):
    modelo = genai.GenerativeModel("gemini-1.5-flash")
    respuesta = modelo.generate_content(texto_usuario)
    return respuesta.text

if __name__ == "__main__":
    texto_reconocido = escuchar_voz()
    print("Texto reconocido:", texto_reconocido)

    if "Error" not in texto_reconocido and "no se" not in texto_reconocido.lower():
        respuesta = generar_respuesta(texto_reconocido)
        print("Respuesta de Gemini:\n", respuesta)
    else:
        print("No se puede enviar texto a Gemini.")
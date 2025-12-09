
import os
import ollama
import chromadb
from chromadb.utils import embedding_functions
import pyttsx3
import speech_recognition as sr
import fitz
import docx

# configs
PASTA_DOCS = "/home/jeielsantos/projeto_llm/documentos"
MODELO_AI = "deepseek-r1:8b"

engine = pyttsx3.init()
def he_speaks(text):
    engine.say(text)
    engine.runAndWait()

def listen_command():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Diga algo .....")
        audio = r.listen(source)
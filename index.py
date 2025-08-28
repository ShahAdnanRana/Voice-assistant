import os
import speech_recognition as sr
import datetime
import pyttsx3
import wikipedia
import webbrowser
from openai import audio
import pyttsx3
import pyaudio

def say(text):
    engine=pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

def takeCommand():
    r=sr.Recognizer()
    with sr.Microphone() as source:
        audio=r.listen(source)
        try:
            query=r.recognize_google(audio,language='en-in')
            print(query)
            return query
        except Exception as e:
            return "Sorry ! I can not understand"

strftime = datetime.datetime.now().strftime("%H:%M:%S")

say("hello I am Jarvis! how can I help you")
while True:
    print("Listening......!")
    text=takeCommand()
    sites=[['open google','https://www.google.com'],['open facebook','https://www.facebook.com'],['open youtube','https://www.youtube.com']]

    for site in sites:
        if site[0] in text.lower():
            webbrowser.open(site[1])
    if "open music " in text.lower():
        os.startfile('output.mp3')
    elif 'tell time' in text.lower():
        strftime = datetime.datetime.now().strftime("%H:%M:%S")
        say(f'SIR THE TIME IS{strftime}')
    elif 'wikipedia' in query:
        speak("Searching wikipedia")
    elif 'open id'in text.lower():
        os.system(f'open D:\\hello.txt')
    elif text=='stop':
        break
    say(text)



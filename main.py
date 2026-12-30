import speech_recognition as sr
import pyttsx3
import subprocess
import webbrowser
import musiclibrary
import client
import requests
from gtts import gTTS
import pygame
import os

pygame.mixer.init()



newsapi = "YOUR NEWS API KEY" #its free
#Get News

def get_news():
        news = requests.get(f"https://newsapi.org/v2/top-headlines?country=us&apiKey={newsapi}")
        if news.status_code == 200:
            data = news.json()
            articles = data.get("articles", [])
            for a in articles[:2]:
                title = a["title"]
                if title:
                    print(title)
                    speak(title)
        else:
                speak("Sorry I couldn't fetch the news")



# OLD Speak Function
def speak_old(text):
    engine = pyttsx3.init("sapi5")
    engine.say(text)
    engine.runAndWait()
    del engine

#Google Speak
def speak(text):
    file = gTTS(text)
    file.save("temp.mp3")

    #Now executing the file
    pygame.mixer.music.load("temp.mp3")
    pygame.mixer.music.play()

    # pausing the script so it can speak without interuption
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)

    #unloading the file so it get stopped and we can remove it
    pygame.mixer.music.unload()

    os.remove("temp.mp3")


#playing music
def play(link):
    webbrowser.open(link)


if __name__ == "__main__": 
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Calibrating......")
        r.adjust_for_ambient_noise(source, duration=2)
        while True:
           
           try: 
               print("Listening........")
               audio = r.listen(source, timeout = 5)
               print("Transcribing....")
               command = r.recognize_google(audio)
               print(command)
               if "hey subject" in command.lower():
                  speak("Subject has been Activated")
                  break
           except sr.UnknownValueError:
              print("Couldn't Understand - Try Again")
           except sr.WaitTimeoutError:
               print("Timed Out")
           except sr.RequestError:
               print("Couldn't conect with the server")
           except Exception as e:
               print(f"Something went wrong: {e}")
        while True:
            try:
                r.pause_threshold = 2
                print("Listening......")
                audio = r.listen(source, timeout=5)
                command = r.recognize_google(audio)
                print(command)
                if "open chrome" in command.lower():
                    print("Opening Chrome.......")
                    subprocess.Popen(r"C:\Program Files\Google\Chrome\Application\chrome.exe")
                elif command.lower().startswith("play"):
                    song = command.lower().split(" ", 1)[1]
                    link = musiclibrary.music.get(song)
                    play(link)
                elif "news" in command.lower():
                    get_news()
                elif "you may exit now" == command.lower():
                    speak("Thank you, Subject is In active now")
                    break
                        
                else:
                    output = client.ai_process(command)
                    print(output)
                    speak(output)
            
            except sr.UnknownValueError:
                print("Couldn't Understand - Try Again")
            except sr.WaitTimeoutError:
                print("Timed Out")
            except sr.RequestError:
                print("Couldn't conect with the server")
            except Exception as e:
                print(f"Something went wrong: {e}")
import random
from time import time
from types import new_class
import pyttsx3
import datetime
import requests
import speech_recognition as sr
import wikipedia
import webbrowser
import os
import cv2
from wikipedia import exceptions
from wikipedia.wikipedia import random
from requests import get
import pywhatkit as kit
import sys
import pyjokes
import pyautogui

# import smtplib


# ------------------- voice-------------------------------------------


engine = pyttsx3.init("sapi5")
voices = engine.getProperty("voices")

engine.setProperty("voice",voices[0].id)

# ------------------speak function-----------------------------------


def speak(audio):
    engine.say(audio)
    engine.runAndWait()

# ------------------wishme function-----------------------------------


def wishMe():
    hour = int(datetime.datetime.now().hour)
    if hour>=0 and hour<12:
        speak("Good Morning!")

    elif hour>=12 and hour<18:
        speak("Good afternoon!")
    
    else:
        speak("Good Evening!")

    speak("I am Jarvis Sir. Please tell me how may I help you")

# -------------------take command function---------------------


def takeCommand():
    #speech input
    r = sr.Recognizer()
    with sr.Microphone(device_index = 1) as source:
        print("Listening....")
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        print("Recognizing...")
        query = r.recognize_google(audio , language = 'en-in')
        print(f"User said: {query}\n")
    
    except Exception as e:
        # print(e)
        print("Say that Again please... ")
        return "None"
    return query
# -------------------------news function----------------------------


# def news():
#     main_url = "https://newapi.org/v2/top-headlines?source=techcrunch&apiKey=bf76ffc85a284c3b892769083ad9346b"

#     main_page = requests.get(main_url).json()
#     articles = main_page["articles"]
#     head = []
#     day = ["first" , "second" , "third" , "fourth" , "fifth" , "sixth" , "seventh" , "eighth" , "ninth" , "tenth"]
#     for ar in articles:
#         head.append(ar["title"])
#     for i in range(len(day)):
#         speak(f"{day[i]} : {head[i]}")


# -----------------------send mail function------------------------


# To send a email??
# def sendemail(to , content):
#     server = smtplib.SMTP("smpt.gmail.com" , 587)
#     server.ehlo()
#     server.starttls()
#     server.login("youremail@gmail.com" , "your-password")
#     server.sendmail("youremail@gmail.com" , to , content)
#     server.close()



if __name__ ==  "__main__":
    wishMe()
    while True:
        query = takeCommand().lower()
        
        #logic for executing task based on query

# ------------------------wiki-------------------------------

        if 'wikipedia' in query:
            speak("searching wikipedia...")
            query = query.replace("wikipedia","")
            results= wikipedia.summary(query, sentences=2)
            speak("According to wikipedia")
            speak(results)

# ----------------------youtube--------------------------------

        elif "open youtube" in query:
            webbrowser.open("youtube.com")

# ---------------------google---------------------------------

        elif "open google" in query:
            speak("what do you want to search in google")
            cm = takeCommand().lower()
            webbrowser.open("{cn}")

# --------------------stackoverflow---------------------------

        elif "open stackoverflow" in query:
            webbrowser.open("stackoverflow.com")

# -------------------music------------------------------------

        elif "play music" in query:
            music_dir = "C:\\Users\\Ansh\\Music"
            songs = os.listdir(music_dir)
            # rd = random.choice(songs)
            for song in songs:
                if song.endswith(".mp3"):
                    os.startfile(os.path.join(music_dir , song))

# -------------------------time-------------------------------

        elif "time" in query:
            strtime = datetime.datetime.now().strftime("%H:%M:%S")
            speak(f"Sir, its {strtime}")

# ---------------------vscode----------------------------------

        elif "open vs code" in query:
            vscodepath = "C:\\Users\\Ansh\\AppData\\Local\\Programs\\Microsoft VS Code\\Code.exe"
            os.startfile(vscodepath)

        # elif "email to ansh" in query:
        #     try:
        #         speak("What should I say")
        #         content = takeCommand()
        #         to = "anshyourEmail@gmail.com"
        #         sendemail(to , content)
        #         speak("Email has been sent")
        #     except Exception as e:
        #         print(e)
        #         speak("sorry, can proceed further")

#-------------------notepad------------------------- 

        elif "open notepad" in query:
            notepath = "C:\\Windows\\System32\\notepad.exe"
            os.startfile(notepath)

        elif "close notepad" in query:
            speak("okay sir , closing notepad")
            os.system("taskkill /f /in notepad.exe")

# ----------------------setalarm-----------------------
        elif "set alarm" in query:
            nn = int(datetime.datetime.now().hour)
            if nn==22:
                music_dir = "C:\\Users\\Ansh\\Music"
                songs = os.listdir(music_dir)
                os.startfile(os.path.join(music_dir , songs[0]))

# ----------------------cmd-----------------------

        elif "open command prompt" in query:
            os.system("start cmd")

# ----------------------camera-----------------------

        elif "open camera" in query:
            cam = cv2.VideoCapture(0)
            while True:
                ret , img = cam.read()
                cv2.imshow("webcam" , img)
                k = cv2.waitKey(50)
                if k==27:
                    break
            cam.release()
            cv2.destroyAllWindows()

        elif "close camera" in query:
            speak("okay sir , closing camera")
            os.system("taskkill /f /in camera.exe")

# ----------------------ip address-----------------------

        elif "ip address" in query:
            ip = get("https://api.ipify.org").text
            speak(f"Your ip address is {ip} ")

# ----------------------youtube song-----------------------

        elif "play song on youtube" in query:
            kit.playonyt("see you again")

# ----------------------joke-----------------------

        elif "tell me a joke" in query:
            joke  = pyjokes.get_joke()
            speak(joke)

# ----------------------switch window-----------------------

        elif "switch the window" in query:
            pyautogui.keyDown("alt")
            pyautogui.press("tab")
            time.sleep(1)
            pyautogui.KeyUp("alt")


        # elif "tell me news" in query:
        #     speak("please wait ,feteching the latest data ")
        #     news()


# ------------------------------my location-------------------------------------


        elif "where am i" in query or "tell me my location" in query or "where are we jarvis" in query:
            speak("okay, let me check")
            speak("fetching data")
            try:
                ipAdd = requests.get("https://api.ipify.org").text
                print(ipAdd)
                url = "https://get.geojs.io/v1/ip/geo/" + ipAdd + ".json"
                geo_request = requests.get(url)
                geo_data = geo_request.json()
                city = geo_data["city"]
                country = geo_data["country"]
                speak(f"sir i am not sure, but i think we are in {city} cit of {country} country")
            except Exception as e:
                speak("Sorry sir, needed to fetch more data")
                pass
        
# -------------------------------screenshot-------------------------------

        elif "take screenshot" in query:
            speak("sir , please tell me name for the screenshot file")
            name  =  takeCommand().lower()
            speak("sir please hold the screen for fews seconds, i am taking screenshot")
            time.sleep(3)
            img = pyautogui.screenshot()
            img.save(f"{name}.png")
            speak(" i am done sir the screenshot is taken and saved in our mainfolder , i am ready for next command")
        
# ------------------------------stop program----------------------------

        elif "no thanks" in query:
            speak("Honour to serve you sir , have a good day ")
            sys.exit()

        elif "jarvis sleep" in query:
            speak("Turning off Jarvis")
            sys.exit()


# ------------------------------Power-----------------------------------


        elif "shut down the system" in query:
            os.system("shutdown /s /t 5")

        elif "restart the system" in query:
            os.system("shutdown /r /t 5")

        elif "sleep the system" in query:
            os.system("rundll32.exe powrprof.dll,SetSuspendState 0,1,0")

        else:
            speak(query)
        
        speak("Sir , do you have any other task for me ")


        





        


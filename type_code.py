import pyautogui
import keyboard
import time
import os

def hello_world():
    os.startfile("notepad.exe")

    time.sleep(1)

    pyautogui.moveTo(1730, 664)
    pyautogui.click()
    
    keyboard.write("print(\"Hello World!\")", delay=0.03)
    keyboard.send("ctrl+s")

    time.sleep(3)
    
    keyboard.write("program.py", delay=0.03)
    
    keyboard.press("enter")
    time.sleep(0.5)
    keyboard.release("enter")

def user_input():
    os.startfile("notepad.exe")

    time.sleep(1)

    pyautogui.moveTo(1730, 664)
    pyautogui.click()
    
    keyboard.write("name = input(\"What is your name?\")\nprint(\"Welcome, \" + name)", delay=0.03)
    keyboard.send("ctrl+s")

    time.sleep(3)
    
    keyboard.write("program.py", delay=0.03)
    
    keyboard.press("enter")
    time.sleep(0.5)
    keyboard.release("enter")

def main():
    print("Options: ")
    print("1. Hello World! program in Python")
    print("2. User input program in Python")

    input_text = input("You: ")

    if input_text == "1":
        hello_world()
    elif input_text == "2":
        user_input()
    else:
        print("zilAI: Invalid option. Please choose a valid option.")
        main()

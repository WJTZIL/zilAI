import pyautogui
import keyboard
import time

def main():
    url = input("Enter the URL you want to open: ")
    url = url.replace("https://", "www.").replace("http://", "www.")

    pyautogui.moveTo(-841, 70)
    pyautogui.click()

    keyboard.write("https://" + url, delay=0.03)

    keyboard.press("enter")
    time.sleep(0.5)
    keyboard.release("enter")
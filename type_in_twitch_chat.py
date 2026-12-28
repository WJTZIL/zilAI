import pyautogui
import keyboard
import time

def main():
    print("Make sure your browser is open and the current tab is Twitch and it must be in the stream and the chat MUST be visible for it to work.")

    twitch_message = input("Enter the message you want to send: ")

    pyautogui.moveTo(-211, 1323)
    pyautogui.click()

    keyboard.write(twitch_message, delay=0.03)

    keyboard.press("enter")
    time.sleep(0.5)
    keyboard.release("enter")
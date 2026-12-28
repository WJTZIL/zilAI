import pyautogui
import keyboard
import time

def main():
    print("Make sure your browser is open and the current tab is Discord and it must be in the channel or the DM for it to work.")

    discord_message = input("Enter the message you want to send: ")

    pyautogui.moveTo(-1571, 1342)
    pyautogui.click()

    keyboard.write(discord_message, delay=0.03)

    keyboard.press("enter")
    time.sleep(0.5)
    keyboard.release("enter")
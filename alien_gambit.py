import pyautogui
import keyboard
import time

def main():
    pyautogui.moveTo(-841, 70)
    pyautogui.click()

    keyboard.write("https://lichess.org/study/vug8FFhv", delay=0.03)

    keyboard.press("enter")
    time.sleep(0.5)
    keyboard.release("enter")

    time.sleep(5)  # Wait for the page to load

    pyautogui.moveTo(-1247, 892)
    pyautogui.click()

    pyautogui.moveTo(-1248, 662)
    pyautogui.click()

    next_button()

    pyautogui.moveTo(-1356, 888)
    pyautogui.click()

    pyautogui.moveTo(-1357, 662)
    pyautogui.click()

    next_button()

    pyautogui.moveTo(-1576, 997)
    pyautogui.click()

    pyautogui.moveTo(-1350, 883)
    pyautogui.click()

    next_button()

    pyautogui.moveTo(-1349, 893)
    pyautogui.click()

    pyautogui.moveTo(-1236, 671)
    pyautogui.click()

    next_button()

    pyautogui.moveTo(-1247, 659)
    pyautogui.click()

    pyautogui.moveTo(-1024, 549)
    pyautogui.click()

    next_button()

    pyautogui.moveTo(-1022, 557)
    pyautogui.click()

    pyautogui.moveTo(-1134, 327)
    pyautogui.click()

    reset_button()

def reset_button():
    pyautogui.moveTo(-715, 987)
    pyautogui.click()

def next_button():
    pyautogui.moveTo(-716, 993)
    pyautogui.click()
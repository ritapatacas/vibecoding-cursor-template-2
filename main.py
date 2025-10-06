import pyautogui
import time

print("Mouse jiggler started! Press Ctrl+C to stop.")

while True:
    pyautogui.move(10, 0)   # Move mouse right by 10 pixels
    time.sleep(1)           # Wait 1 second
    pyautogui.move(-10, 0)  # Move mouse back left by 10 pixels
    time.sleep(1)           # Wait 1 second


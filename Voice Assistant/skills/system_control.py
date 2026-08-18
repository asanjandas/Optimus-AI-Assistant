import os
import pyautogui


def take_screenshot():
    image = pyautogui.screenshot()
    image.save("screenshot.png")


def shutdown_pc():
    os.system("shutdown /s /t 5")


def restart_pc():
    os.system("shutdown /r /t 5")


def lock_pc():
    os.system(
        "rundll32.exe user32.dll,LockWorkStation"
    )
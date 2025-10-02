import time

import keyboard
import pyautogui
from selenium import webdriver
from selenium_stealth import stealth
import cv2


chrome_options = webdriver.ChromeOptions()
chrome_options.add_argument("start-maximized")
chrome_options.add_argument('user-agent=YOUR_CUSTOM_USER_AGENT')

chrome_options.add_experimental_option("detach", True)
""""(260, 810, 529, 281)"""
"""driver.forward() poruszanie sie wzgledem historii przegladania
driver.back()"""

driver = webdriver.Chrome(options=chrome_options)
stealth(driver,
        languages=["en-US", "en"],
        vendor="Google Inc.",
        platform="Win32",
        webgl_vendor="Intel Inc.",
        renderer="Intel Iris OpenGL Engine",
        fix_hairline=True,
        )
driver.get("https://elgoog.im/t-rex/")

""""Box(left=np.int64(0), top=np.int64(536), width=1918, height=339)"""
is_on = True
pyautogui.press("space")

while is_on:
    im1 = pyautogui.screenshot()


import pyautogui
from selenium import webdriver
from selenium_stealth import stealth
import pydirectinput

chrome_options = webdriver.ChromeOptions()
chrome_options.add_argument("start-maximized")
chrome_options.add_argument('user-agent=YOUR_CUSTOM_USER_AGENT')

chrome_options.add_experimental_option("detach", True)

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
pyautogui.FAILSAFE = False

while is_on:

    for obj in ["c1.png", "c2.png", "c3.png", "c4.png", "c7.png", "c8.png", "c9.png", "c10.png",
                "c12.png"]:
        try:
            obj_cord = pyautogui.locateOnScreen(obj, grayscale=True, confidence=0.45, region=(164, 600, 570, 800))
            if (obj_cord[1] >= 790 and obj == "c9.png") or (obj_cord[1] >= 790 and obj == "c12.png"):
                pydirectinput.press("down")
                print(f"DOWN UNDER:{obj}: {obj_cord[1]}")

            print(f"spacer over:{obj}:{obj_cord[0]}, height:{obj_cord[1]}")
            pydirectinput.press("space")


        except pyautogui.ImageNotFoundException:
            pass

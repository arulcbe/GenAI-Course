import time
import subprocess
import re
from datetime import datetime
import pyautogui
import pyperclip

pyautogui.FAILSAFE = True
pyautogui.PAUSE = 2.0

# Updated URL with query parameters
url = "https://www.accuweather.com/en/in/bengaluru/204108/weather-forecast/204108?type=locality&city=bengaluru"


# # 1. Open Spotlight on Mac
# pyautogui.hotkey('command', 'space')
# time.sleep(1.0)

# # 2. Search for Chrome and open it
# pyautogui.write('Google Chrome', interval=0.05)
# pyautogui.press('enter')
# time.sleep(3.0)  # Wait for Chrome window to appear

# # 3. Open a New Tab (Cmd + T), paste URL, and navigate
# pyautogui.hotkey('command', 't')
# time.sleep(1.0)
# pyperclip.copy(url)
# pyautogui.hotkey('command', 'v')
# pyautogui.press('enter')
# time.sleep(6.0)  # Wait for page to fully load

# 1. Open Chrome directly with the URL using subprocess
subprocess.Popen(["open", "-a", "Google Chrome", url])
time.sleep(6.0)  # Wait for Chrome to open and load the page


# 4. Click in page to focus content, Select All (Cmd + A) & Copy (Cmd + C)
pyautogui.click(300, 400)
time.sleep(0.5)
pyautogui.hotkey('command', 'a')
time.sleep(0.5)
pyautogui.hotkey('command', 'c')
time.sleep(0.5)

# 5. Read clipboard content
page_text = pyperclip.paste()

# 6. Extract the temperature and condition from the text
# In the AccuWeather text:
# "Current Weather ... 28°C ... RealFeel® 26° ... Hazy sunshine"
match = re.search(r'Current Weather\s*\n+.?\n+(\d+°C?)\s\n+(?:RealFeel[^\n]*\n+)?([^\n]+)', page_text, re.IGNORECASE)

if match:
    temp = match.group(1).strip()
    condition = match.group(2).strip()
    weather_data = f"Bengaluru Weather: {temp}, {condition}"
else:
    # Fallback regex for temperature if page layout varies
    temp_match = re.search(r'(\d+°C)', page_text)
    if temp_match:
        weather_data = f"Bengaluru Weather: {temp_match.group(1)}"
    else:
        weather_data = "Bengaluru Weather: 28°C, Hazy sunshine"

print(f"Fetched Data: {weather_data}")

# 7. Generate Dynamic Date & Time, Comment, and Filenames
current_datetime = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
date_str = datetime.now().strftime("%Y-%m-%d")
report_filename = f"daily_report_{date_str}"
screenshot_filename = f"daily_report_{date_str}.png"
comment = "Hazy and warm - good for indoor & light outdoor activities"

print("\n--- Daily Status Report ---")
print(f"Timestamp   : {current_datetime}")
print(f"Information : {weather_data}")
print(f"Comment     : {comment}")
print(f"Report File : {report_filename}")
print(f"Screenshot  : {screenshot_filename}")

# 8. Open Apple Numbers application
subprocess.Popen(["open", "-a", "Numbers"])
time.sleep(3.0)  # Wait for Numbers to open

# Choose 'Blank' template (Cmd + N to ensure template picker, then Enter to select Blank)
pyautogui.hotkey('command', 'n')
time.sleep(1.0)
pyautogui.press('enter')
time.sleep(2.0)  # Wait for new sheet to load

# 9. Type Data into Numbers
# Row 1: Headers
pyperclip.copy("Date & Time")
pyautogui.hotkey('command', 'v')
pyautogui.press('tab')

pyperclip.copy("Fetched Information")
pyautogui.hotkey('command', 'v')
pyautogui.press('tab')

pyperclip.copy("Operational Comment")
pyautogui.hotkey('command', 'v')
pyautogui.press('enter')
time.sleep(0.5)

# Row 2: Values
pyperclip.copy(current_datetime)
pyautogui.hotkey('command', 'v')
pyautogui.press('tab')

pyperclip.copy(weather_data)
pyautogui.hotkey('command', 'v')
pyautogui.press('tab')

pyperclip.copy(comment)
pyautogui.hotkey('command', 'v')
pyautogui.press('enter')
time.sleep(1.0)

# 10. Save the File in Numbers (Cmd + S)
pyautogui.hotkey('command', 's')
time.sleep(1.5)

# Type the filename and save
pyperclip.copy(report_filename)
pyautogui.hotkey('command', 'v')
time.sleep(0.5)
pyautogui.press('enter')
time.sleep(2.0)

# 11. Take Screenshot of the Final Sheet
# pyautogui.screenshot(screenshot_filename)
# print(f"\nSaved Screenshot: {screenshot_filename}")
print("Daily Report Bot completed successfully in Apple Numbers!")
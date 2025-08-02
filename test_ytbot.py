from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time

# Test configuration - no input required
URL = "https://youtu.be/dQw4w9WgXcQ"  # Rick Roll for testing
DRIVERS = 2  # Start with 2 windows for testing
RefRate = 10

print(f"Using URL: {URL}")
print(f"Opening {DRIVERS} browser windows")

# Chrome options for better automation
chrome_options = Options()
chrome_options.add_argument("--disable-blink-features=AutomationControlled")
chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
chrome_options.add_experimental_option('useAutomationExtension', False)

driver = []

for i in range(DRIVERS):
    print(f"Opening browser window {i+1}...")
    # Use Selenium 4.6+ automatic driver management
    driver.append(webdriver.Chrome(options=chrome_options))
    
    # Hide automation indicators
    driver[i].execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
    
    print(f"Navigating to URL: {URL}")
    driver[i].get(URL)
    
    # Wait for page to fully load
    time.sleep(5)
    
    # Check if we're on the right page
    current_url = driver[i].current_url
    print(f"Current URL for window {i+1}: {current_url}")
    
    # Try to play the video by clicking the play button first, then space
    try:
        # Look for YouTube play button and click it
        play_button = driver[i].find_element(By.CSS_SELECTOR, "button.ytp-large-play-button")
        play_button.click()
        print(f"Clicked play button for window {i+1}")
    except:
        # If play button not found, try space key
        action = ActionChains(driver[i])
        action.send_keys(Keys.SPACE)
        action.perform()
        print(f"Pressed space key for window {i+1}")
    
    time.sleep(2)

print("All windows opened successfully! Starting refresh loop...")

# Run for a limited time for testing (5 cycles)
for cycle in range(5):
    print(f"Cycle {cycle + 1}/5 - Waiting {RefRate} seconds before next refresh...")
    time.sleep(RefRate)
    for j in range(DRIVERS):
        try:
            print(f"Refreshing window {j+1}...")
            driver[j].refresh()
            time.sleep(3)  # Wait for page to load after refresh
            
            # Try to play the video again after refresh
            try:
                # First try clicking the play button
                play_button = driver[j].find_element(By.CSS_SELECTOR, "button.ytp-large-play-button")
                play_button.click()
                print(f"Clicked play button for window {j+1}")
            except:
                # If no play button, try space key
                action = ActionChains(driver[j])
                action.send_keys(Keys.SPACE)
                action.perform()
                print(f"Pressed space key for window {j+1}")
            
            print(f"Successfully refreshed and played video in window {j+1}")
        except Exception as e:
            print(f"Error with driver {j+1}: {e}")
            continue

print("Test completed! Closing all browser windows...")
for i in range(len(driver)):
    try:
        driver[i].quit()
        print(f"Closed window {i+1}")
    except:
        pass

print("YouTube bot test finished!")

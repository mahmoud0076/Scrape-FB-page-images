from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import requests
import os
import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import random


browser = webdriver.Firefox()
folder = 'downloaded_prescriptions'
os.makedirs(folder, exist_ok=True)

def download_image(url, folder):
    try:
        response = requests.get(url)
        if response.status_code == 200:
            filename = os.path.join(folder, url.split("/")[-1])
            with open(filename, 'wb') as f:
                f.write(response.content)
            print(f'Downloaded: {filename}')
    except Exception as e:
        print(f'Could not download {url}. Reason: {e}')

#the page i am trying to access
browser.get('https://www.facebook.com/groups/1624144207891356')
email_elem = browser.find_element(By.ID, ":rm:")  # Locate by ID
#u have to access through your facebook account
email_elem.send_keys("facebook user name account")

password_elem = browser.find_element(By.ID, ":rp:")  # Locate by ID
password_elem.send_keys("facebook password account")
password_elem.send_keys(Keys.RETURN)

time.sleep(50)

print("start scroling...")
browser.execute_script("window.scrollTo(0, 1000);")

try:
    link = WebDriverWait(browser, 10).until(
        EC.element_to_be_clickable((By.XPATH, "(//a[contains(@aria-label, 'Voir tout')])[2]"))  # Note the [2] for the second link
    )
    print("Link found, clicking...")
    link.click()  # Click the link
except Exception as e:
    print(f"Error finding or clicking the link: {e}")

last_height = browser.execute_script("return document.body.scrollHeight")
time.sleep(10)
downloaded_images = set()
index = 0
while True:
    print("Scrolling...")
    browser.execute_script("window.scrollBy(0, 1000);")
    
    time.sleep(random.randint(8, 14))

    # Find all image elements
    img_elements = browser.find_elements(By.TAG_NAME, 'img')
    
    # Download each image
    for img in img_elements:
        src = img.get_attribute('src')
        if src and src not in downloaded_images:  # Check if the src is not None and not already downloaded
            try:
                response = requests.get(src)
                if response.status_code == 200:
                    filename = os.path.join('downloaded_prescriptions', f'image_{str(index)}.jpg')
                    index += 1
                    with open(filename, 'wb') as file:
                        file.write(response.content)
                    downloaded_images.add(src)  # Add the URL to the set
                    print(f"Downloaded {filename}")
                else:
                    print(f"Failed to download image {src} (status code: {response.status_code})")
            except Exception as e:
                print(f"Error downloading image {src}: {e}")
        
    new_height = browser.execute_script("return document.body.scrollHeight")
    
    if new_height == last_height:
        print("Reached the bottom of the page.")
        break

    last_height = new_height
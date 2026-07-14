import time

from selenium import webdriver
from selenium.common import StaleElementReferenceException
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

options = Options()
# options.add_argument("--headless=new")
options.add_argument("--disable-gpu")
# prefs = {
#     "profile.default_content_setting_values.notifications": 2
# }
# options.add_experimental_option("prefs", prefs)
# options.add_argument("--no-sandbox")
# options.add_argument("--disable-dev-shm-usage")
options.add_argument("--disable-notifications")
options.add_argument("--disable-background-networking")
options.add_argument("--disable-sync")
options.add_argument("--log-level=3")

driver = webdriver.Chrome(options=options)
driver.get("https://www.yatra.com/")
driver.maximize_window()

wait = WebDriverWait(driver, 10)
assert driver.title == "Yatra.com – Best Travel Website. Book Flights, Hotels, Trains, Holidays & Bus Tickets"

wait.until(EC.presence_of_element_located((By.XPATH, "//button[text()='Search']")))
from_city = wait.until(EC.element_to_be_clickable((By.XPATH, "//div[@role='Combobox']/p[text()='Departure From']")))
from_city.click()
# time.sleep(10)
from_city_2 = wait.until(EC.presence_of_element_located((By.XPATH, "//input[@id='input-with-icon-adornment']")))
from_city_2.send_keys("Hyd")
# driver.find_element(By.XPATH,"//input[@id='fromCity']").send_keys("Hyd")
time.sleep(1)
dropdown_values = driver.find_elements(By.XPATH,"//ul//div/span")

for value in dropdown_values:
    print(value.text)
    if value.text == "Hyderabad":
        driver.find_element(By.XPATH,"//ul/div[@class='MuiBox-root css-0']").click()
        break

going_to = wait.until(EC.element_to_be_clickable((By.XPATH, "//div[@role='Combobox']/p[text()='Going To']")))
going_to.click()
wait.until(EC.presence_of_element_located((By.XPATH, "//input[@id='input-with-icon-adornment']"))).send_keys("Ban")
time.sleep(1)
dropdown_values = driver.find_elements(By.XPATH,"//ul//div/span")

for value in dropdown_values:
    print(value.text)
    if value.text == "Bangalore":
        driver.find_element(By.XPATH,"//ul/div[@class='MuiBox-root css-0']").click()
        break


date_selection = driver.find_element(By.XPATH,"//div[@aria-label='Departure Date inputbox']")
date_selection.click()


import time

from selenium import webdriver
from selenium.common import StaleElementReferenceException
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

options = Options()
# options.add_argument("--headless=True")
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
options.add_argument("--disable-blink-features=AutomationControlled")
options.add_experimental_option(
    "excludeSwitches", ["enable-automation"]
)
options.add_experimental_option('useAutomationExtension', False)

driver = webdriver.Chrome(options=options)
driver.maximize_window()
driver.get("https://www.yatra.com/")

driver.execute_script("""
Object.defineProperty(navigator, 'webdriver', {
    get: () => undefined
})
""")


wait = WebDriverWait(driver, 20)
assert driver.title == "Yatra.com – Best Travel Website. Book Flights, Hotels, Trains, Holidays & Bus Tickets"

wait.until(EC.presence_of_element_located((By.XPATH, "//button[text()='Search']")))
driver.execute_script("""
var frame = document.getElementById(
'webklipper-publisher-widget-container-notification-frame');

if(frame){
    frame.remove();
}
""")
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
        # driver.find_element(By.XPATH,"//ul/div[@class='MuiBox-root css-0']").click()
        wait.until(EC.element_to_be_clickable((By.XPATH, "//ul/div[@class='MuiBox-root css-0']"))).click()
        break

going_to = wait.until(EC.element_to_be_clickable((By.XPATH, "//div[@role='Combobox']/p[text()='Going To']")))
going_to.click()
wait.until(EC.presence_of_element_located((By.XPATH, "//input[@id='input-with-icon-adornment']"))).send_keys("Ban")
time.sleep(1)
dropdown_values = driver.find_elements(By.XPATH,"//ul//div/span")

for value in dropdown_values:
    print(value.text)
    if value.text == "Bangalore":
        # driver.find_element(By.XPATH,"//ul/div[@class='MuiBox-root css-0']").click()
        wait.until(EC.element_to_be_clickable((By.XPATH, "//ul/div[@class='MuiBox-root css-0']"))).click()

        break


# date_selection = driver.find_element(By.XPATH,"//div[@aria-label='Departure Date inputbox']")
date_selection = wait.until(EC.element_to_be_clickable((By.XPATH, "//div[@aria-label='Departure Date inputbox']")))
date_selection.click()


def select_date(month, year, day):

    while True:
        # Get currently displayed months
        months = driver.find_elements(
            By.XPATH,
            "//span[contains(@class,'react-datepicker__current-month')]"
        )

        found = False

        for m in months:
            displayed = m.text.strip()   # Example: July 2026

            if displayed == f"{month} {year}":
                found = True
                break

        if found:
            break

        # Click next month button
        next_btn = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH,
                 "(//button[@aria-label='Next Month'])[2]")
            )
        )
        next_btn.click()

    # Select the required date
    date_xpath = (
        f"//div[@aria-label='Choose {month} {day}th, {year}' "
        f"or contains(@aria-label,'{month} {day}')][1]"
    )

    wait.until(
        EC.element_to_be_clickable((By.XPATH, date_xpath))
    ).click()

select_date( "September", "2026", "15")
wait.until(EC.element_to_be_clickable((By.XPATH, "//button[text()='Search']"))).click()

wait.until(EC.presence_of_element_located((By.XPATH,"//button[text()='View Fares']")))


wait.until(EC.element_to_be_clickable((By.XPATH,"//label/p[text()='1']"))).click()



one_stop = driver.find_elements(By.XPATH,"//div/span[text()='1 Stop']")

driver.execute_script(
    "window.scrollTo(0, document.documentElement.scrollHeight);"
)
for one_stop_text in one_stop:
    if "1 Stop" in one_stop_text.text:
        print("assertion passed")
    else :
        print("failed")

driver.quit()
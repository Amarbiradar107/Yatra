import time

from selenium import webdriver
from selenium.common import StaleElementReferenceException
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

from basefolder.baseclass import select_date


class HomePage:

    SEARCH_BUTTON = "//button[text()='Search']"
    FROM_CITY = "//div[@role='Combobox']/p[text()='Departure From']"
    INPUT = "//input[@id='input-with-icon-adornment']"
    DROPDOWN_VALUES= "//ul//div/span"
    CITY_SELECTION = "//ul/div[@class='MuiBox-root css-0']"
    TO_CITY = "//div[@role='Combobox']/p[text()='Going To']"
    DATE_SELECTION = "//div[@aria-label='Departure Date inputbox']"
    FARES = "//button[text()='View Fares']"
    ONESTOP = "//label/p[text()='1']"
    ONESTOP_FLIGHT = "//div/span[text()='1 Stop']"



    def __init__(self,driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)


    # def select_date(self, month, year, day):
    #     while True:
    #         # Get currently displayed months
    #         months = self.driver.find_elements(
    #             By.XPATH,
    #             "//span[contains(@class,'react-datepicker__current-month')]"
    #         )
    #         found = False
    #         for m in months:
    #             displayed = m.text.strip()  # Example: July 2026
    #             if displayed == f"{month} {year}":
    #                 found = True
    #                 break
    #         if found:
    #             break
    #         # Click next month button
    #         next_btn = self.wait.until(
    #             EC.element_to_be_clickable(
    #                 (By.XPATH,
    #                  "(//button[@aria-label='Next Month'])[2]")
    #             )
    #         )
    #         next_btn.click()
    #     # Select the required date
    #     date_xpath = (
    #         f"//div[@aria-label='Choose {month} {day}th, {year}' "
    #         f"or contains(@aria-label,'{month} {day}')][1]"
    #     )
    #     self.wait.until(
    #         EC.element_to_be_clickable((By.XPATH, date_xpath))
    #     ).click()


    def flight_search(self,from_city,to_city,month,date,year):
        assert self.driver.title == "Yatra.com – Best Travel Website. Book Flights, Hotels, Trains, Holidays & Bus Tickets"
        self.wait.until(EC.presence_of_element_located((By.XPATH, self.SEARCH_BUTTON)))
        self.driver.execute_script("""
        var frame = document.getElementById(
        'webklipper-publisher-widget-container-notification-frame');

        if(frame){
            frame.remove();
        }
        """)
        from_city_visible = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, self.FROM_CITY)))
        from_city_visible.click()

        # time.sleep(10)
        from_city_2 = self.wait.until(EC.presence_of_element_located((By.XPATH, self.INPUT)))
        from_city_2.send_keys(from_city)
        time.sleep(1)
        dropdown_values = self.driver.find_elements(By.XPATH, self.DROPDOWN_VALUES)
        for value in dropdown_values:
            print(value.text)
            if value.text == "Hyderabad":
                # driver.find_element(By.XPATH,"//ul/div[@class='MuiBox-root css-0']").click()
                self.wait.until(EC.element_to_be_clickable((By.XPATH, self.CITY_SELECTION))).click()
                break
        going_to = self.wait.until(EC.presence_of_element_located((By.XPATH, self.TO_CITY)))
        going_to.click()
        self.wait.until(EC.presence_of_element_located((By.XPATH, self.INPUT))).send_keys(to_city)
        time.sleep(1)
        dropdown_values = self.driver.find_elements(By.XPATH, self.DROPDOWN_VALUES)
        for value in dropdown_values:
            print(value.text)
            if value.text == "Bangalore":
                # driver.find_element(By.XPATH,"//ul/div[@class='MuiBox-root css-0']").click()
                self.wait.until(EC.element_to_be_clickable((By.XPATH, self.CITY_SELECTION))).click()
                break

        select_date(self.driver,month, year, date)

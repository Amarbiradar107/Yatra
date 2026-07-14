from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def select_date(driver, month, year, day):
    wait = WebDriverWait(driver, 20)
    while True:
        # Get currently displayed months
        months = driver.find_elements(
            By.XPATH,
            "//span[contains(@class,'react-datepicker__current-month')]"
        )
        found = False
        for m in months:
            displayed = m.text.strip()  # Example: July 2026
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
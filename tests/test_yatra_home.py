from pages.test_home_page import HomePage


class TestFlightSearch:

    def test_flight_search(self,setup):
        driver = setup
        home_test = HomePage(driver)
        home_test.flight_search(from_city="Hyd", to_city="Ban", month="July", date=15, year=2026)







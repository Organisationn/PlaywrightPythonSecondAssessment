from  playwright.sync_api import Page,expect
class HomePage:
    def __init__(self,page:Page):
        self.page = page
        self.departure_city_dd = page.locator('select[name="fromPort"]')
        self.destination_city_dd =  page.locator('select[name="toPort"]')
        self.find_flight_button = page.locator('input[value="Find Flights"]')
    def verify_home_page(self):
        expect(self.find_flight_button).to_be_visible()
    def choose_departue_destination_cities(self):
        self.departure_city_dd.select_option(label='Boston')
        self.destination_city_dd.select_option(label='New York')
    def click_find_flights(self):
        self.find_flight_button.click()
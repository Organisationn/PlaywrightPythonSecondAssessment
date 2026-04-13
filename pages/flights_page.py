from playwright.sync_api import Page,expect
class FlightsPage:
    def __init__(self,page:Page):
        self.page = page
        self.travelworld_text = page.locator('//a[normalize-space()="Travel The World"]')
    def verify_flights_page(self):
        expect(self.travelworld_text).to_be_visible()
    def choose_flight(self, flightname):
        self.page.locator(f'//form[@name="{flightname}"]/../td/input[@value="Choose This Flight"]').click()

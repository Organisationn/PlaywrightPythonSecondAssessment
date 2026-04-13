from playwright.sync_api import Page,expect
from pages.home_page import HomePage
from pages.flights_page import FlightsPage
from pages.purchase_page import PurchasePage
import json
import pytest

def get_json_data():
    with open('./testdata/purchaseform.json')  as f:
        return json.load(f)

@pytest.mark.parametrize("user",get_json_data())
def test_e2e_demo(page:Page,base_url:str,user):
    home_page = HomePage(page)
    flight_page = FlightsPage(page)
    purchase_page = PurchasePage(page)
    page.goto(base_url)
    home_page.choose_departue_destination_cities()
    home_page.click_find_flights()
    flight_page.verify_flights_page()
    flight_page.choose_flight('AL969')
    purchase_page.book_flight(user)
    purchase_page.click_purchase_flight()
    purchase_page.verify_message('Thank you for your purchase today!')
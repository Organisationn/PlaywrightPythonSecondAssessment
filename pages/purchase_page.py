from playwright.sync_api import Page,expect

class PurchasePage:
    def __init__(self,page:Page):
        self.page=page
        self.purchaseflight_button = page.locator('input[value="Purchase Flight"]')

    def book_flight(self, data:dict):
        fields = {
            "inputName": data["fullname"],
            "address": data["address"],
            "city": data["city"],
            "state": data["state"],
            "zipCode": data["zipcode"],
            "creditCardNumber": data["ccnumber"],
            "creditCardMonth": data["ccmonth"],
            "creditCardYear": data["ccyear"],
            "nameOnCard": data["nameoncard"]
        }
        for fieldId,value in fields.items():
            print(f"Filling field: {fieldId} with value: {value}")
            self.page.locator(f'input[id="{fieldId}"]').fill(value)
    def click_purchase_flight(self):
        self.purchaseflight_button.click()
    def verify_message(self, message):
        expect(self.page.locator(f'//*[contains(text(),"{message}")]')).to_be_visible()
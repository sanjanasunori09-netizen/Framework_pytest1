class countries:
    def __init__(self,page):
        self.page=page
        self.countries_dropdown=page.locator('//select[@id="countrySelector"]')

    def country_selector(self):
        self.countries=["USA","UAE","India"]
        for i in self.countries:
            self.countries_dropdown.select_option(label=i)
            self.page.wait_for_timeout(1000)

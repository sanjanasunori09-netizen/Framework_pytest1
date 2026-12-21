class contact:
    def __init__(self,page):
        self.page=page
        self.contact=page.locator('(//a[@href="https://www.tranktechnologies.com/contact"])[1]').click()

    def contact_fill(self):  
        self.page.locator('(//input[@placeholder="Your Name"])[2]').fill("Sanjana")
        self.page.locator('(//input[@placeholder="Your Mail"])[2]').fill("Sanjanasunori09@gmail.com")
        self.page.locator('(//button[text()="Send OTP"])[2]').click()
        self.page.locator('(//input[@placeholder="Enter OTP"])[2]').fill("1234")
        self.page.locator('(//select[@name="service"])[2]').select_option("Web Development")
        self.page.locator('(//input[@placeholder="Your Phone"])[2]').fill("9528680385")
        self.page.locator('(//button[@value="Submit"])[2]').click()
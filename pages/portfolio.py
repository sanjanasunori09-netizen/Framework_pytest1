class portfolio:
    def __init__(self,page):
        self.page=page

        # Portifolio
        self.portfolio=page.locator('//a[text()="Portfolio"]')
        self.p1=page.locator('//a[@href="https://www.icshomework.in/"]')
        self.p2=page.locator('//a[@href="https://www.wingspharma.com/"]')
        self.p3=page.locator('//a[@href="https://arenasonipat.com/"]')
        self.p4=page.locator('//a[@href="https://home360stores.com/"]')
        self.p5=page.locator('(//a[text()="View More"])[5]')
        self.p6=page.locator('//a[@href="https://cordscable.tranktechnologies.com/"]')
        self.p=[self.p1,self.p2,self.p3,self.p4,self.p6]

    def portfolio_op_click(self):
        self.portfolio.click()
        for i in self.p:
            with self.page.context.expect_page() as new_page_info:
                i.click()
            new_tab = new_page_info.value
            new_tab.wait_for_load_state("load")
            new_tab.close()
        self.p5.click()
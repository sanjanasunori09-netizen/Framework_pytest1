class verticals:
    def __init__(self,page):
        self.page = page
        self.verticals=page.locator('(//a[@href="#"])[2]')


        self.trading=page.locator('//li[@data-id="trading"]')
        self.page.wait_for_timeout(3000)


        self.st=page.locator('(//a[@href="https://www.tranktechnologies.com/stock-trading-mobile-app-development-company"])[1]')
        self.pt=page.locator('(//a[@href="https://www.tranktechnologies.com/paper-trading-app-development-company"])[1]')
        self.cfd=page.locator('(//a[@href="https://www.tranktechnologies.com/cfd-trading-app-development-company"])[1]')
        self.agt=page.locator('(//a[@href="https://www.tranktechnologies.com/algo-trading-app-development-company"])[1]')
        self.ct=page.locator('(//a[@href="https://www.tranktechnologies.com/custom-trading-software-development-company"])[1]')
        self.tad=page.locator('(//a[@href="https://www.tranktechnologies.com/stock-trading-development-in-massachusetts"])[1]')
        self.wp=page.locator('(//a[@href="https://www.tranktechnologies.com/webportal-trading-development"])[1]')
        self.trading_options=[self.st,self.pt,self.cfd,self.agt,self.ct,self.tad,self.wp,]
      

        self.retail=page.locator('//strong[text()="Retail and Ecommerce"]')
        # self.ewd=page.locator('(//a[@href="https://www.tranktechnologies.com/ecommerce-web-development-company"])[2]')
        self.ead=page.locator('(//a[@href="https://www.tranktechnologies.com/ecommerce-app-development"])[1]')
        self.retail_op=[self.ead]


        self.healthcare=page.locator ('//strong[text()="Healthcare"]')
        self.dn=page.locator('(//a[@href="https://www.tranktechnologies.com/diet-and-nutrition-app-developement"])[1]')
        self.hta=page.locator('(//a[@href="https://www.tranktechnologies.com/health-tracking-app"])[1]')
        self.healthcare_op=[self.dn,self.hta]


        self.fintech=page.locator('(//a[@href="https://www.tranktechnologies.com/fintech-mobile-app-development-company"])[1]')
        self.sd=page.locator('(//a[@href="https://www.tranktechnologies.com/pos-software-development-company"])[1]')
        self.c=page.locator('(//a[@href="https://www.tranktechnologies.com/cryptocurrency-mobile-app-development-company"])[1]')
        self.fintech_op=[self.sd,self.c]

        self.custom=page.locator('//strong[text()="Custom App"]') 
        self.da=page.locator('(//a[@href="https://www.tranktechnologies.com/desktop-application-development-company"])[1]') 
        self.hrm=page.locator('(//a[@href="https://www.tranktechnologies.com/hrm-application-development-company"])[1]') 
        self.t=page.locator('(//a[@href="https://www.tranktechnologies.com/travel-mobile-app-development-company"])[1]') 
        self.dating=page.locator('(//a[@href="https://www.tranktechnologies.com/dating-app-development-company"])[1]') 
        self.crm=page.locator('(//a[@href="https://www.tranktechnologies.com/usa/custom-crm-development-company-usa"])[1]') 
        self.custom_op=[self.da,self.hrm,self.t,self.dating,self.crm]


    def trading_options_click(self):



        for option in self.trading_options:

            self.verticals.hover()

            self.trading.hover()

            option.click()
            self.page.wait_for_load_state('load')
        

    def retail_op_click(self):

        for op in self.retail_op:
            self.verticals.hover()
            self.retail.hover()
            op.click()
            self.page.wait_for_load_state('load')

    def healthcare_op_click(self):
        for op in self.healthcare_op:
            self.verticals.hover()
            self.healthcare.hover()
            op.click()
            self.page.wait_for_load_state('load')


    def fintech_op_click(self):
        for op in self.fintech_op:
            self.verticals.hover()
            self.fintech.hover()
            op.click()
            self.page.wait_for_load_state('load')




    def custom_op_click(self):
        for op in self.custom_op:
            self.verticals.hover()
            self.custom.hover()
            op.click() 
            self.page.wait_for_load_state('load')
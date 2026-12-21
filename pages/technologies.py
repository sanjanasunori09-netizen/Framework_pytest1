class technologies:
    def __init__(self,page):
        self.page=page
        self.technologies=page.locator('(//a[@href="#"])[5]')


        self.ecommerce=page.locator('//strong[text()="eCommerce Development"]')
        self.md=page.locator('(//a[@href="https://www.tranktechnologies.com/magento-development"])[1]') 
        self.cd=page.locator('(//a[@href="https://www.tranktechnologies.com/codeigniter-development"])[1]') 
        self.bc=page.locator('(//a[@href="https://www.tranktechnologies.com/big-commerce"])[1]')
        self.ccd=page.locator('(//a[@href="https://www.tranktechnologies.com/cs-cart-development"])[1]') 
        self.nc=page.locator('(//a[@href="https://www.tranktechnologies.com/nopcommerce-design-and-development-company"])[1]')
        self.ecommerce_op=[self.md,self.cd,self.bc,self.ccd,self.nc]


        self.mobile=page.locator('//strong[text()="Mobile App Development"]')
        self.rc=page.locator('(//a[@href="https://www.tranktechnologies.com/react-native-mobile-app-development"])[1]')
        self.xad=page.locator('(//a[@href="https://www.tranktechnologies.com/xamarin-mobile-app-development"])[1]') 
        self.fmd=page.locator('(//a[@href="https://www.tranktechnologies.com/flutter-mobile-app-development"])[1]')
        self.sad=page.locator('(//a[@href="https://www.tranktechnologies.com/swift-mobile-app-development"])[1]')
        self.emd=page.locator('(//a[@href="https://www.tranktechnologies.com/enterprise-mobile-app-development"])[1]')

        self.mobile_op=[self.rc,self.xad,self.fmd,self.sad,self.emd]


    def ecommerce_op_click(self):
        for op in self.ecommerce_op:
          self.technologies.hover()
          self.ecommerce.hover() 
          op.click()
        self.page.wait_for_load_state('load')



    def mobile_op_click(self):
        for op in self.mobile_op:
          self.technologies.hover()
          self.mobile.hover() 
          op.click()
        self.page.wait_for_load_state('load') 
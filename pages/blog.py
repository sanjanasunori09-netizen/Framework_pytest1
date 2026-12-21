class blog:
    def __init__(self,page):
        self.page = page


        self.blog=page.locator('(//a[@href="https://www.tranktechnologies.com/blog/"])[1]') 
        


        self.ai=page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/app-development/"])[2]')
        self.b=page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/artificial-intelligence/"])[1]')
        self.c=page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/content-marketing/"])[1]')
        self.d=page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/crm-development/"])[1]')
        self.e=page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/digital-marketing/"])[1]')
        self.f=page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/ecommerce-development/"])[1]')
        self.g=page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/email-marketing/"])[1]')
        self.h=page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/graphic-design/"])[1]')
        self.i=page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/software-it-company/"])[1]')
        self.j=page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/software-development/"])[1]')
        self.k=page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/ui-ux-design/"])[1]')
        self.l=page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/web-development/"])[1]')

        self.blog_op=[self.ai,self.b,self.c,self.d,self.e,self.f,self.g,self.h,self.i,self.j,self.k,self.l] 


    def blog_op_click(self):
        for i in self.blog_op:
            self.blog.click()
            i.click()
            self.page.wait_for_load_state('load')    
            self.page.go_back()  
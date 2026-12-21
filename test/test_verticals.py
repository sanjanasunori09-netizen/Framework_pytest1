import pytest

from pages.verticals import verticals

@pytest.mark.smoke
def test_trading(page):
    tr= verticals(page)
    tr.trading_options_click()


@pytest.mark.smoke
def test_retail(page):
    rt=verticals(page)
    rt.retail_op_click()  

@pytest.mark.smoke
def test_healthcare(page):
    hc=verticals(page)
    hc.healthcare_op_click()  

@pytest.mark.smoke
def test_custom(page):
    c=verticals(page)
    c.custom_op_click()

@pytest.mark.smoke
def test_fintech(page):
    f=verticals(page)
    f.custom_op_click()
    



    
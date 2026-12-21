
import pytest

from pages.technologies import technologies

@pytest.mark.smoke
def test_ecommerce(page):
    e=technologies(page)
    e.ecommerce_op_click()

@pytest.mark.smoke
def test_mobile(page):
    m=technologies(page)
    m.mobile_op_click()
import pytest

from pages.portfolio import portfolio


@pytest.mark.portfolio
def test_portfolio(page):
    port = portfolio(page)
    port.portfolio_op_click()
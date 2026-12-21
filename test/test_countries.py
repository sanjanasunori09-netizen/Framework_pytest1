
import pytest

from pages.countries import countries
@pytest.mark.smoke

def test_countries(page):
    c=countries(page)
    c.country_selector()

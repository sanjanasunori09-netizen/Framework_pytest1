import pytest

from pages.contact import contact

@pytest.mark.smoke
def test_contact(page):
    c=contact(page)
    c.contact_fill()
    
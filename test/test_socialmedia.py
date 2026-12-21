
import pytest

from pages.socialmedia import socialmedia
@pytest.mark.smoke

def test_socialmedia(page):
    tt=socialmedia(page)
    tt.socialmediapageclick()
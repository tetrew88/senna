"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.displays.statusLight import *
from tests.commons.commonElementTests_u import *

class Test_statusLight_u(CommonElementTests_u, unittest.TestCase):
    """
        testing class of the StatusLight

            heritage:
                CommonElementTests_u

            test list (in addition to the inherited tests):
                color
    """

    coreClass = StatusLight
    values = {"lightColor": "error"}
    badValues = {"lightColor": ["#12", 1]}

    def test_color(self):
        assert self.get_picture(self.instance).pixelColor(6, 50).name() == GRAPHIC_THEME_COLORS["error"]

"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.displays.banners.alertBanner import *
from tests.commons.commonElementTests_u import *

class Test_alertBanner_u(CommonElementTests_u, unittest.TestCase):
    """
        testing class of the AlertBanner

            heritage:
                CommonElementTests_u

            test list (in addition to the inherited tests):
                level
    """

    coreClass = AlertBanner
    values = {"alertLevel": "error"}
    badValues = {"alertLevel": ["accent", 1]}

    def test_level(self):
        for level in GRAPHIC_ALERT_LEVELS:
            self.instance.alertLevel = level
            assert self.instance.get_banner_color() == level
            assert GRAPHIC_THEME_COLORS[level] in self.get_colors(self.get_picture(self.instance))

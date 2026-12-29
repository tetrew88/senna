"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.displays.label import *
from tests.commons.commonElementTests_u import *

class Test_label_u(CommonElementTests_u, unittest.TestCase):
    """
        testing class of the Label

            heritage:
                CommonElementTests_u

            test list (in addition to the inherited tests):
                color
    """

    coreClass = Label
    values = {"labelSize": "title", "labelColor": "accent", "labelAlignment": "center", "labelIsBold": True}
    badValues = {"labelSize": [1, None], "labelColor": ["#12", 1], "labelAlignment": ["top", 1], "labelIsBold": [1, "True"]}

    def test_color(self):
        self.instance.displayText = "Temperature"
        assert GRAPHIC_THEME_COLORS["accent"] in self.get_colors(self.get_picture(self.instance))

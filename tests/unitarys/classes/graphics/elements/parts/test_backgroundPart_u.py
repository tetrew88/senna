"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.parts.backgroundPart import *
from tests.commons.commonElementTests_u import *

class Test_backgroundPart_u(CommonElementTests_u, unittest.TestCase):
    """
        testing class of the BackgroundPart

            heritage:
                CommonElementTests_u

            test list (in addition to the inherited tests):
                draw part
                get radius
    """

    coreClass = BackgroundPart
    values = {"partSecondColor": "#123456", "partRadius": 7}
    badValues = {"partSecondColor": ["#12", 1], "partRadius": [-2, "1"]}

    def test_draw_part(self):
        part = self.create(elementArea=[0, 0, 200, 100], partColor="#ff0000", partSecondColor="", partRadius=0, partOpacity=100)
        assert self.get_colors(self.draw_in_picture(lambda painter, width, height: part.draw_part(painter), 200, 100)) == {"#ff0000"}
        part.partSecondColor = "#0000ff"
        assert len(self.get_colors(self.draw_in_picture(lambda painter, width, height: part.draw_part(painter), 200, 100))) > 10

    def test_get_radius(self):
        assert self.instance.get_radius() == 7
        self.instance.partRadius = GRAPHIC_THEME_RADIUS
        assert self.instance.get_radius() == GRAPHIC_THEME_SIZES["radius"]
        self.instance.elementArea = [0, 0, 100, 10]
        assert self.instance.get_radius() == 5

"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.parts.graphicPart import *
from tests.commons.commonElementTests_u import *

class Test_graphicPart_u(CommonElementTests_u, unittest.TestCase):
    """
        testing class of the GraphicPart

            heritage:
                CommonElementTests_u

            test list (in addition to the inherited tests):
                get theme color
                draw part
    """

    coreClass = GraphicPart
    values = {"partColor": "accent", "partOpacity": 90}
    badValues = {"partColor": ["#12", 1], "partOpacity": [-1, 101, "1"]}

    def test_get_theme_color(self):
        assert self.instance.get_theme_color("card") == GRAPHIC_THEME_COLORS["card"]
        assert self.instance.get_theme_color("#010203") == "#010203"

    def test_draw_part(self):
        # the daughters write this method: nothing is drawn here
        assert self.get_colors(self.draw_in_picture(lambda painter, width, height: self.instance.draw_part(painter), 200, 100)) == set()

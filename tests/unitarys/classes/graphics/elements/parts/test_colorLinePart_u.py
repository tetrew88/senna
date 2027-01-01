"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.parts.colorLinePart import *
from tests.commons.commonElementTests_u import *

class Test_colorLinePart_u(CommonElementTests_u, unittest.TestCase):
    """
        testing class of the ColorLinePart

            heritage:
                CommonElementTests_u

            test list (in addition to the inherited tests):
                line
    """

    coreClass = ColorLinePart

    def test_line(self):
        part = self.create(elementArea=[0, 0, 200, 100], partSecondColor="#ff0000", partRadius=0)
        picture = self.draw_in_picture(lambda painter, width, height: part.draw_part(painter), 200, 100)
        reds = [picture.pixelColor(x, 50).red() for x in (2, 100, 197)]
        assert reds[0] < 10 and 120 < reds[1] < 135 and reds[2] > 245
        assert picture.pixelColor(100, 5) == picture.pixelColor(100, 95)

        # only one color
        part.partSecondColor = ""
        assert self.get_colors(self.draw_in_picture(lambda painter, width, height: part.draw_part(painter), 200, 100)) == {"#000000"}

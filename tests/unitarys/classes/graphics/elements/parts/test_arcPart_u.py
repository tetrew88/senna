"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.parts.arcPart import *
from tests.commons.commonElementTests_u import *

class Test_arcPart_u(CommonElementTests_u, unittest.TestCase):
    """
        testing class of the ArcPart

            heritage:
                CommonElementTests_u

            test list (in addition to the inherited tests):
                draw part
    """

    coreClass = ArcPart
    values = {"partPercentage": 60}
    badValues = {"partPercentage": [-1, 101, "1"]}

    def test_draw_part(self):
        part = self.create(elementArea=[0, 0, 100, 100], partColor="#ff0000", partPercentage=50, partOpacity=100)
        picture = self.draw_in_picture(lambda painter, width, height: part.draw_part(painter), 100, 100)
        assert picture.pixelColor(5, 50).name() == "#ff0000"
        assert picture.pixelColor(94, 50).alpha() == 0

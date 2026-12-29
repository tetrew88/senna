"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.parts.circlePart import *
from tests.commons.commonElementTests_u import *

class Test_circlePart_u(CommonElementTests_u, unittest.TestCase):
    """
        testing class of the CirclePart

            heritage:
                CommonElementTests_u

            test list (in addition to the inherited tests):
                draw part
    """

    coreClass = CirclePart

    def test_draw_part(self):
        part = self.create(elementArea=[0, 0, 200, 100], partColor="#ff0000", partOpacity=100)
        picture = self.draw_in_picture(lambda painter, width, height: part.draw_part(painter), 200, 100)
        assert picture.pixelColor(100, 50).name() == "#ff0000"
        assert picture.pixelColor(20, 50).alpha() == 0

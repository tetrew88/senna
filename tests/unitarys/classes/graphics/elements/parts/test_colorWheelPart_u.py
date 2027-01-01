"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.parts.colorWheelPart import *
from tests.commons.commonElementTests_u import *

class Test_colorWheelPart_u(CommonElementTests_u, unittest.TestCase):
    """
        testing class of the ColorWheelPart

            heritage:
                CommonElementTests_u

            test list (in addition to the inherited tests):
                wheel
    """

    coreClass = ColorWheelPart

    def draw(self, part):
        return self.draw_in_picture(lambda painter, width, height: part.draw_part(painter), 200, 100)

    def test_wheel(self):
        part = self.create(elementArea=[0, 0, 200, 100])
        picture = self.draw(part)
        # white in the center, pure colors near the border: red on the right, cyan on the left
        assert picture.pixelColor(100, 50).lightness() > 250
        red, cyan = picture.pixelColor(147, 50), picture.pixelColor(53, 50)
        assert red.red() > 240 and red.green() < 40
        assert cyan.red() < 40 and cyan.green() > 240
        assert picture.pixelColor(30, 50).alpha() == 0

        # the picture of the wheel is kept, until the size changes
        firstPicture = part._wheelPicture
        self.draw(part)
        assert part._wheelPicture is firstPicture
        part.elementArea = [0, 0, 50, 50]
        self.draw(part)
        assert part._wheelPicture is not firstPicture

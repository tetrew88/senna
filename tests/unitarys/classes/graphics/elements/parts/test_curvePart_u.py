"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.parts.curvePart import *
from tests.commons.commonElementTests_u import *

class Test_curvePart_u(CommonElementTests_u, unittest.TestCase):
    """
        testing class of the CurvePart

            heritage:
                CommonElementTests_u

            test list (in addition to the inherited tests):
                points
                draw part
    """

    coreClass = CurvePart
    values = {"partLines": [[[0, 50], [50, 50]], [[75, 50]]], "partAreas": [[[0, 25], [50, 25], [50, 75], [0, 75]]]}
    badValues = {"partLines": [5, [5], [[5]], [[[0]]], [[[0, 101]]], [[[-1, 0]]], [[["0", 0]]]], "partAreas": ["a", [[[0, 0, 0]]]]}

    def test_points(self):
        part = self.create(elementArea=[10, 20, 200, 100])
        assert part.get_places([[0, 0], [50, 50], [100, 100]]) == [(10, 20), (110, 70), (210, 120)]
        # the list received stays the one of the element
        part.partLines.clear()
        assert part.partLines == self.values["partLines"]

    def test_draw_part(self):
        part = self.create(elementArea=[0, 0, 100, 100], partColor="#ff0000")
        picture = self.draw_in_picture(lambda painter, width, height: part.draw_part(painter), 100, 100)
        # the line, the lonely point, the pale area and the hole
        assert [picture.pixelColor(x, 50).name() for x in [25, 75]] == ["#ff0000", "#ff0000"]
        assert 0 < picture.pixelColor(25, 35).alpha() < 100
        assert picture.pixelColor(62, 50).alpha() == 0

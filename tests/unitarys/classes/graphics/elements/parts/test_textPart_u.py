"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.parts.textPart import *
from tests.commons.commonElementTests_u import *

class Test_textPart_u(CommonElementTests_u, unittest.TestCase):
    """
        testing class of the TextPart

            heritage:
                CommonElementTests_u

            test list (in addition to the inherited tests):
                draw part
    """

    coreClass = TextPart
    values = {"partText": "hello", "partSize": "title", "partFont": "title", "partAlignment": "right", "partIsBold": True}
    badValues = {"partText": [1, None], "partSize": [1, None], "partFont": [1, None], "partAlignment": ["top", 1], "partIsBold": [1, "True"]}

    def test_draw_part(self):
        self.instance.elementArea = [0, 0, 200, 100]
        colors = self.get_colors(self.draw_in_picture(lambda painter, width, height: self.create(elementArea=[0, 0, 200, 100], partColor="accent", partOpacity=100).draw_part(painter), 200, 100))
        assert GRAPHIC_THEME_COLORS["accent"] in colors

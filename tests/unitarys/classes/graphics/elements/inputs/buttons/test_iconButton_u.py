"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.inputs.buttons.iconButton import *
from tests.commons.commonElementTests_u import *

class Test_iconButton_u(CommonElementTests_u, unittest.TestCase):
    """
        testing class of the IconButton

            heritage:
                CommonElementTests_u

            test list (in addition to the inherited tests):
                icon color
                place parts
    """

    coreClass = IconButton
    values = {"buttonIcon": "A", "buttonPicturePath": "", "buttonIconColor": "good"}
    badValues = {"buttonIcon": [1, None], "buttonPicturePath": [1, None], "buttonIconColor": ["#12", 1]}

    def test_icon_color(self):
        self.instance.buttonIsMain = False

        for color, partColor in [("good", "good"), ("", "text")]:
            self.instance.buttonIconColor = color
            self.instance.place_parts(100, 100)
            assert self.instance.get_part("icon").partColor == partColor

    def test_place_parts(self):
        self.instance.inputText = "Cold"
        self.instance.place_parts(200, 100)
        assert self.instance.get_part("text").elementArea[3] == GRAPHIC_LINE_HEIGHT
        self.instance.inputText = ""
        self.instance.place_parts(200, 100)
        assert self.instance.get_part("text").elementArea[3] == 0
        assert self.instance.get_part("icon").elementArea == [0, 15, 200, 70]

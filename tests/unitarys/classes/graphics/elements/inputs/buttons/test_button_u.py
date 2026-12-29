"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.inputs.buttons.button import *
from tests.commons.commonElementTests_u import *

class Test_button_u(CommonElementTests_u, unittest.TestCase):
    """
        testing class of the Button

            heritage:
                CommonElementTests_u

            test list (in addition to the inherited tests):
                colors
    """

    coreClass = Button
    values = {"buttonIsMain": True}
    badValues = {"buttonIsMain": [1, "True"]}

    def test_colors(self):
        button = self.create(buttonIsMain=False)
        assert (button.get_background_color(), button.get_text_color()) == ("track", "text")
        button.buttonIsMain = True
        assert (button.get_background_color(), button.get_text_color()) == ("accent", "accentText")
        button.on_press((1, 1))
        assert (button.get_background_color(), button.get_text_color()) == ("secondAccent", "accentText")
        button.on_release((1, 1))
        assert button.get_background_color() == "accent"

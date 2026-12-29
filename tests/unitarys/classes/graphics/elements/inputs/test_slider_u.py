"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.inputs.slider import *
from tests.commons.commonElementTests_u import *

class Test_slider_u(CommonElementTests_u, unittest.TestCase):
    """
        testing class of the Slider

            heritage:
                CommonElementTests_u

            test list (in addition to the inherited tests):
                get percentage
                without widget
    """

    coreClass = Slider
    values = {"sliderValue": 20, "sliderMinimum": 10, "sliderMaximum": 50}
    badValues = {"sliderValue": ["1", None, True, float("nan")], "sliderMinimum": ["1", None, True, float("nan")], "sliderMaximum": ["1", None, True, float("nan")]}

    def test_get_percentage(self):
        assert self.instance.get_percentage() == 25
        self.instance.sliderValue = 1000
        assert self.instance.get_percentage() == 100
        self.instance.sliderValue = -1000
        assert self.instance.get_percentage() == 0
        self.instance.sliderMaximum = 10
        assert self.instance.get_percentage() == 0

    def test_without_widget(self):
        self.instance.choose_value((10, 10))
        assert self.instance.sliderValue == 20

"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.inputs.slider import *
from tests.commons.commonElementTests_s import *

class Test_slider_s(CommonElementTests_s, unittest.TestCase):
    """
        security testing class of the Slider

            heritage:
                CommonElementTests_s
    """

    coreClass = Slider
    values = {"sliderValue": 20, "sliderMinimum": 10, "sliderMaximum": 50}

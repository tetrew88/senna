"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.parts.colorWheelPart import *
from tests.commons.commonElementTests_f import *

class Test_colorWheelPart_f(CommonElementTests_f, unittest.TestCase):
    """
        functional testing class of the ColorWheelPart

            heritage:
                CommonElementTests_f
    """

    coreClass = ColorWheelPart

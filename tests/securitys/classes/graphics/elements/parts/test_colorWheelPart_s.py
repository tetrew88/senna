"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.parts.colorWheelPart import *
from tests.commons.commonElementTests_s import *

class Test_colorWheelPart_s(CommonElementTests_s, unittest.TestCase):
    """
        security testing class of the ColorWheelPart

            heritage:
                CommonElementTests_s
    """

    coreClass = ColorWheelPart

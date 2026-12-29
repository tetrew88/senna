"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.parts.lightPart import *
from tests.commons.commonElementTests_f import *

class Test_lightPart_f(CommonElementTests_f, unittest.TestCase):
    """
        functional testing class of the LightPart

            heritage:
                CommonElementTests_f
    """

    coreClass = LightPart

"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.parts.lightPart import *
from tests.commons.commonElementTests_s import *

class Test_lightPart_s(CommonElementTests_s, unittest.TestCase):
    """
        security testing class of the LightPart

            heritage:
                CommonElementTests_s
    """

    coreClass = LightPart

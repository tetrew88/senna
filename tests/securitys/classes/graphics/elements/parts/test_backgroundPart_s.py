"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.parts.backgroundPart import *
from tests.commons.commonElementTests_s import *

class Test_backgroundPart_s(CommonElementTests_s, unittest.TestCase):
    """
        security testing class of the BackgroundPart

            heritage:
                CommonElementTests_s
    """

    coreClass = BackgroundPart
    values = {"partSecondColor": "#123456", "partRadius": 7}

"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.parts.backgroundPart import *
from tests.commons.commonElementTests_f import *

class Test_backgroundPart_f(CommonElementTests_f, unittest.TestCase):
    """
        functional testing class of the BackgroundPart

            heritage:
                CommonElementTests_f
    """

    coreClass = BackgroundPart
    values = {"partSecondColor": "#123456", "partRadius": 7}

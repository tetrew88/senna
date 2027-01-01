"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.parts.colorLinePart import *
from tests.commons.commonElementTests_f import *

class Test_colorLinePart_f(CommonElementTests_f, unittest.TestCase):
    """
        functional testing class of the ColorLinePart

            heritage:
                CommonElementTests_f
    """

    coreClass = ColorLinePart

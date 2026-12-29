"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.parts.circlePart import *
from tests.commons.commonElementTests_f import *

class Test_circlePart_f(CommonElementTests_f, unittest.TestCase):
    """
        functional testing class of the CirclePart

            heritage:
                CommonElementTests_f
    """

    coreClass = CirclePart

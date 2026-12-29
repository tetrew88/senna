"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.parts.circlePart import *
from tests.commons.commonElementTests_s import *

class Test_circlePart_s(CommonElementTests_s, unittest.TestCase):
    """
        security testing class of the CirclePart

            heritage:
                CommonElementTests_s
    """

    coreClass = CirclePart

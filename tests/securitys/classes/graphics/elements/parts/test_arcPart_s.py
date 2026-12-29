"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.parts.arcPart import *
from tests.commons.commonElementTests_s import *

class Test_arcPart_s(CommonElementTests_s, unittest.TestCase):
    """
        security testing class of the ArcPart

            heritage:
                CommonElementTests_s
    """

    coreClass = ArcPart
    values = {"partPercentage": 60}

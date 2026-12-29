"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.parts.arcPart import *
from tests.commons.commonElementTests_f import *

class Test_arcPart_f(CommonElementTests_f, unittest.TestCase):
    """
        functional testing class of the ArcPart

            heritage:
                CommonElementTests_f
    """

    coreClass = ArcPart
    values = {"partPercentage": 60}

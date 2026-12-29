"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.parts.borderPart import *
from tests.commons.commonElementTests_s import *

class Test_borderPart_s(CommonElementTests_s, unittest.TestCase):
    """
        security testing class of the BorderPart

            heritage:
                CommonElementTests_s
    """

    coreClass = BorderPart
    values = {"partIsForced": True}

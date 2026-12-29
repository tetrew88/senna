"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.parts.borderPart import *
from tests.commons.commonElementTests_f import *

class Test_borderPart_f(CommonElementTests_f, unittest.TestCase):
    """
        functional testing class of the BorderPart

            heritage:
                CommonElementTests_f
    """

    coreClass = BorderPart
    values = {"partIsForced": True}

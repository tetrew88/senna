"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.parts.shadowPart import *
from tests.commons.commonElementTests_f import *

class Test_shadowPart_f(CommonElementTests_f, unittest.TestCase):
    """
        functional testing class of the ShadowPart

            heritage:
                CommonElementTests_f
    """

    coreClass = ShadowPart

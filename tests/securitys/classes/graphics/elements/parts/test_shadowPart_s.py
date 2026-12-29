"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.parts.shadowPart import *
from tests.commons.commonElementTests_s import *

class Test_shadowPart_s(CommonElementTests_s, unittest.TestCase):
    """
        security testing class of the ShadowPart

            heritage:
                CommonElementTests_s
    """

    coreClass = ShadowPart

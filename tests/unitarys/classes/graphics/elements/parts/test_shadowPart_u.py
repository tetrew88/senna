"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.parts.shadowPart import *
from tests.commons.commonElementTests_u import *

class Test_shadowPart_u(CommonElementTests_u, unittest.TestCase):
    """
        testing class of the ShadowPart

            heritage:
                CommonElementTests_u
    """

    coreClass = ShadowPart

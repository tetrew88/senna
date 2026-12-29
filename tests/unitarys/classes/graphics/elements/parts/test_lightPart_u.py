"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.parts.lightPart import *
from tests.commons.commonElementTests_u import *

class Test_lightPart_u(CommonElementTests_u, unittest.TestCase):
    """
        testing class of the LightPart

            heritage:
                CommonElementTests_u
    """

    coreClass = LightPart

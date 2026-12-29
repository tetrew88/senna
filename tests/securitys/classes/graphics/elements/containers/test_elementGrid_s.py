"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.containers.elementGrid import *
from tests.commons.commonElementTests_s import *

class Test_elementGrid_s(CommonElementTests_s, unittest.TestCase):
    """
        security testing class of the ElementGrid

            heritage:
                CommonElementTests_s
    """

    coreClass = ElementGrid

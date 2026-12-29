"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.displays.graphicDisplay import *
from tests.commons.commonElementTests_s import *

class Test_graphicDisplay_s(CommonElementTests_s, unittest.TestCase):
    """
        security testing class of the GraphicDisplay

            heritage:
                CommonElementTests_s
    """

    coreClass = GraphicDisplay
    values = {"displayText": "Temperature"}

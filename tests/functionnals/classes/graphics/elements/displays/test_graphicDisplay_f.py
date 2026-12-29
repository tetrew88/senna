"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.displays.graphicDisplay import *
from tests.commons.commonElementTests_f import *

class Test_graphicDisplay_f(CommonElementTests_f, unittest.TestCase):
    """
        functional testing class of the GraphicDisplay

            heritage:
                CommonElementTests_f
    """

    coreClass = GraphicDisplay
    values = {"displayText": "Temperature"}

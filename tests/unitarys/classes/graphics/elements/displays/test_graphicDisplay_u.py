"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.displays.graphicDisplay import *
from tests.commons.commonElementTests_u import *

class Test_graphicDisplay_u(CommonElementTests_u, unittest.TestCase):
    """
        testing class of the GraphicDisplay

            heritage:
                CommonElementTests_u
    """

    coreClass = GraphicDisplay
    values = {"displayText": "Temperature"}
    badValues = {"displayText": [1, None]}

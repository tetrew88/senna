"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.parts.graphicPart import *
from tests.commons.commonElementTests_s import *

class Test_graphicPart_s(CommonElementTests_s, unittest.TestCase):
    """
        security testing class of the GraphicPart

            heritage:
                CommonElementTests_s
    """

    coreClass = GraphicPart
    values = {"partColor": "accent", "partOpacity": 90}

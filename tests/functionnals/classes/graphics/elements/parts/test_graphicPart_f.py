"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.parts.graphicPart import *
from tests.commons.commonElementTests_f import *

class Test_graphicPart_f(CommonElementTests_f, unittest.TestCase):
    """
        functional testing class of the GraphicPart

            heritage:
                CommonElementTests_f
    """

    coreClass = GraphicPart
    values = {"partColor": "accent", "partOpacity": 90}

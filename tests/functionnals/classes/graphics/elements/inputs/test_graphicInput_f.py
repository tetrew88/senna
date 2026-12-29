"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.inputs.graphicInput import *
from tests.commons.commonElementTests_f import *

class Test_graphicInput_f(CommonElementTests_f, unittest.TestCase):
    """
        functional testing class of the GraphicInput

            heritage:
                CommonElementTests_f
    """

    coreClass = GraphicInput
    values = {"inputText": "Light"}

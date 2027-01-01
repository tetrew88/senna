"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.parts.curvePart import *
from tests.commons.commonElementTests_f import *

class Test_curvePart_f(CommonElementTests_f, unittest.TestCase):
    """
        functional testing class of the CurvePart

            heritage:
                CommonElementTests_f
    """

    coreClass = CurvePart
    values = {"partLines": [[[0, 50], [50, 50]], [[75, 50]]], "partAreas": [[[0, 25], [50, 25], [50, 75], [0, 75]]]}

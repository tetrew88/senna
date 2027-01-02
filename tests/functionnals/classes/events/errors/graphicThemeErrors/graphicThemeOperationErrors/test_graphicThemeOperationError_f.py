"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeOperationErrors.graphicThemeOperationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_graphicThemeOperationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the GraphicThemeOperationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = GraphicThemeOperationError
    target = GraphicThemeTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeOperationErrors.graphicThemeOperationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_graphicThemeOperationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the GraphicThemeOperationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = GraphicThemeOperationError
    target = GraphicThemeTarget()

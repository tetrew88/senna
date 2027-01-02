"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeComparisonErrors.graphicThemeComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_graphicThemeComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the GraphicThemeComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = GraphicThemeComparisonError
    target = GraphicThemeTarget()

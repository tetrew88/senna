"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeComparisonErrors.graphicThemeComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_graphicThemeComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the GraphicThemeComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = GraphicThemeComparisonError
    target = GraphicThemeTarget()

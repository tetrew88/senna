"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeComparisonErrors.incompatibleGraphicThemeComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleGraphicThemeComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleGraphicThemeComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleGraphicThemeComparison
    target = GraphicThemeTarget()

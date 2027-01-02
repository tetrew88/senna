"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeComparisonErrors.incompatibleGraphicThemeComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleGraphicThemeComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleGraphicThemeComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleGraphicThemeComparison
    target = GraphicThemeTarget()

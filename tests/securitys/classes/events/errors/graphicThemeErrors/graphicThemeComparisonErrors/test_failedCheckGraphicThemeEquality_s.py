"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeComparisonErrors.failedCheckGraphicThemeEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckGraphicThemeEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckGraphicThemeEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckGraphicThemeEquality
    target = GraphicThemeTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeComparisonErrors.failedCheckGraphicThemeEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckGraphicThemeEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckGraphicThemeEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckGraphicThemeEquality
    target = GraphicThemeTarget()

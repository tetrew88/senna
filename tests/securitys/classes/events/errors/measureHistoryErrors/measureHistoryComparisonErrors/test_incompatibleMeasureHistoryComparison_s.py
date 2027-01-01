"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryComparisonErrors.incompatibleMeasureHistoryComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleMeasureHistoryComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleMeasureHistoryComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleMeasureHistoryComparison
    target = MeasureHistoryTarget()

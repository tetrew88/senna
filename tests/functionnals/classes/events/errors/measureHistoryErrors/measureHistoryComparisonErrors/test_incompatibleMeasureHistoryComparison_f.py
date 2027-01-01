"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryComparisonErrors.incompatibleMeasureHistoryComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleMeasureHistoryComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleMeasureHistoryComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleMeasureHistoryComparison
    target = MeasureHistoryTarget()

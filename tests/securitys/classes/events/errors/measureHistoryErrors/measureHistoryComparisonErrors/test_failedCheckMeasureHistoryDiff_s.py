"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryComparisonErrors.failedCheckMeasureHistoryDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckMeasureHistoryDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckMeasureHistoryDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckMeasureHistoryDiff
    target = MeasureHistoryTarget()

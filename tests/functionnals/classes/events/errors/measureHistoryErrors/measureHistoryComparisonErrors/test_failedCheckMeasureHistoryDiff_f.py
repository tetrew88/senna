"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryComparisonErrors.failedCheckMeasureHistoryDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckMeasureHistoryDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckMeasureHistoryDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckMeasureHistoryDiff
    target = MeasureHistoryTarget()

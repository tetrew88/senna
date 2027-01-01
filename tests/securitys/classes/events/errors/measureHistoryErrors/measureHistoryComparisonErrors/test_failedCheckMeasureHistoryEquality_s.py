"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryComparisonErrors.failedCheckMeasureHistoryEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckMeasureHistoryEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckMeasureHistoryEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckMeasureHistoryEquality
    target = MeasureHistoryTarget()

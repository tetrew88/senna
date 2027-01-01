"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryComparisonErrors.failedCheckMeasureHistoryEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckMeasureHistoryEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckMeasureHistoryEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckMeasureHistoryEquality
    target = MeasureHistoryTarget()

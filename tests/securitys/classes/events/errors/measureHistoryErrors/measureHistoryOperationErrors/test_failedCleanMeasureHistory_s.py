"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryOperationErrors.failedCleanMeasureHistory import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCleanMeasureHistory_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCleanMeasureHistory

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCleanMeasureHistory
    target = MeasureHistoryTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryStateErrors.failedLockMeasureHistory import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockMeasureHistory_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockMeasureHistory

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockMeasureHistory
    target = MeasureHistoryTarget()

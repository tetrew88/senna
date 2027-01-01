"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryStateErrors.failedUnlockMeasureHistory import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockMeasureHistory_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockMeasureHistory

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockMeasureHistory
    target = MeasureHistoryTarget()

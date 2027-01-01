"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryStateErrors.failedLockMeasureHistory import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockMeasureHistory_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockMeasureHistory

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockMeasureHistory
    target = MeasureHistoryTarget()

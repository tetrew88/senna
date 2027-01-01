"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryStateErrors.failedUnlockMeasureHistory import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockMeasureHistory_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockMeasureHistory

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockMeasureHistory
    target = MeasureHistoryTarget()

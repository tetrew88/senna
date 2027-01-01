"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryStorageErrors.failedUnregisterMeasureHistory import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterMeasureHistory_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterMeasureHistory

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterMeasureHistory
    target = MeasureHistoryTarget()

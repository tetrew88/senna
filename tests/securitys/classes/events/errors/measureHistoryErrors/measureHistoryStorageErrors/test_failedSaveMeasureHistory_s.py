"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryStorageErrors.failedSaveMeasureHistory import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSaveMeasureHistory_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSaveMeasureHistory

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSaveMeasureHistory
    target = MeasureHistoryTarget()

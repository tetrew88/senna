"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryOperationErrors.failedRecordMeasureHistory import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRecordMeasureHistory_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRecordMeasureHistory

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRecordMeasureHistory
    target = MeasureHistoryTarget()

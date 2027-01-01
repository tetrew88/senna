"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryOperationErrors.failedRecordMeasureHistory import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRecordMeasureHistory_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRecordMeasureHistory

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRecordMeasureHistory
    target = MeasureHistoryTarget()

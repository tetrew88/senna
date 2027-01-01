"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistorySerializationErrors.failedSerializeMeasureHistory import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeMeasureHistory_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeMeasureHistory

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeMeasureHistory
    target = MeasureHistoryTarget()

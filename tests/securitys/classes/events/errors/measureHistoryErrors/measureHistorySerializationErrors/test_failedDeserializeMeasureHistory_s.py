"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistorySerializationErrors.failedDeserializeMeasureHistory import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeMeasureHistory_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeMeasureHistory

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeMeasureHistory
    target = MeasureHistoryTarget()

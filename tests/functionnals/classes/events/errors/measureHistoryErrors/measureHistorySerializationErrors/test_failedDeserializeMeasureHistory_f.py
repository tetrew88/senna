"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistorySerializationErrors.failedDeserializeMeasureHistory import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeMeasureHistory_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeMeasureHistory

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeMeasureHistory
    target = MeasureHistoryTarget()

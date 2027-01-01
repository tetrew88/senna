"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistorySerializationErrors.failedSerializeMeasureHistory import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeMeasureHistory_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeMeasureHistory

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeMeasureHistory
    target = MeasureHistoryTarget()

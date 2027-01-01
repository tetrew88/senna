"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryStorageErrors.failedUnregisterMeasureHistory import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterMeasureHistory_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterMeasureHistory

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterMeasureHistory
    target = MeasureHistoryTarget()

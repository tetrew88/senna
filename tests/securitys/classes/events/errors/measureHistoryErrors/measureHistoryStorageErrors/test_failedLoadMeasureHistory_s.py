"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryStorageErrors.failedLoadMeasureHistory import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadMeasureHistory_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadMeasureHistory

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadMeasureHistory
    target = MeasureHistoryTarget()

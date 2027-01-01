"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryStorageErrors.failedRegisterMeasureHistory import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterMeasureHistory_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterMeasureHistory

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterMeasureHistory
    target = MeasureHistoryTarget()

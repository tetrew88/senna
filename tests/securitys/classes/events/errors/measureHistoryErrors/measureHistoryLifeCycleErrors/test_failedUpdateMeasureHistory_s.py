"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryLifeCycleErrors.failedUpdateMeasureHistory import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateMeasureHistory_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateMeasureHistory

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateMeasureHistory
    target = MeasureHistoryTarget()

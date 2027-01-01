"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryLifeCycleErrors.failedCreateMeasureHistory import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateMeasureHistory_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateMeasureHistory

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateMeasureHistory
    target = MeasureHistoryTarget()

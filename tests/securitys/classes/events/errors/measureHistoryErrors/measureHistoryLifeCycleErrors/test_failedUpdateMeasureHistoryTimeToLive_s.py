"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryLifeCycleErrors.failedUpdateMeasureHistoryTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateMeasureHistoryTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateMeasureHistoryTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateMeasureHistoryTimeToLive
    target = MeasureHistoryTarget()

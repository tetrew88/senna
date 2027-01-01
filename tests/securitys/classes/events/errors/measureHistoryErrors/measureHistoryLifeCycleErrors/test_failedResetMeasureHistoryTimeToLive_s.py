"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryLifeCycleErrors.failedResetMeasureHistoryTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetMeasureHistoryTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetMeasureHistoryTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetMeasureHistoryTimeToLive
    target = MeasureHistoryTarget()

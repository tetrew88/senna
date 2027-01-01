"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryLifeCycleErrors.failedResetMeasureHistoryTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetMeasureHistoryTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetMeasureHistoryTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetMeasureHistoryTimeToLive
    target = MeasureHistoryTarget()

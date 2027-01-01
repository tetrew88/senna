"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryLifeCycleErrors.failedUpdateMeasureHistoryTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateMeasureHistoryTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateMeasureHistoryTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateMeasureHistoryTimeToLive
    target = MeasureHistoryTarget()

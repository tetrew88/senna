"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryLifeCycleErrors.failedInitializeMeasureHistory import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeMeasureHistory_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeMeasureHistory

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeMeasureHistory
    target = MeasureHistoryTarget()

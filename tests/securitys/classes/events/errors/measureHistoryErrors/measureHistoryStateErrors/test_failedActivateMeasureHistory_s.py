"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryStateErrors.failedActivateMeasureHistory import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateMeasureHistory_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateMeasureHistory

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateMeasureHistory
    target = MeasureHistoryTarget()

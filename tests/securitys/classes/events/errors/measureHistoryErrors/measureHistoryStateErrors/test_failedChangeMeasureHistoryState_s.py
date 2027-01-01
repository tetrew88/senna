"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryStateErrors.failedChangeMeasureHistoryState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeMeasureHistoryState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeMeasureHistoryState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeMeasureHistoryState
    target = MeasureHistoryTarget()

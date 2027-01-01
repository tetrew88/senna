"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryStateErrors.failedChangeMeasureHistoryPriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeMeasureHistoryPriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeMeasureHistoryPriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeMeasureHistoryPriority
    target = MeasureHistoryTarget()

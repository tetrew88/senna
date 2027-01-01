"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryStateErrors.failedDisableMeasureHistory import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableMeasureHistory_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableMeasureHistory

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableMeasureHistory
    target = MeasureHistoryTarget()

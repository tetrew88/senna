"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryAccessErrors.failedInspectMeasureHistory import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectMeasureHistory_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectMeasureHistory

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectMeasureHistory
    target = MeasureHistoryTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryAccessErrors.failedCheckMeasureHistoryChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckMeasureHistoryChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckMeasureHistoryChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckMeasureHistoryChecksum
    target = MeasureHistoryTarget()

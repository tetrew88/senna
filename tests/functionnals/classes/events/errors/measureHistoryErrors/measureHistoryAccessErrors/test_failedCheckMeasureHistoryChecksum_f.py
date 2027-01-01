"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryAccessErrors.failedCheckMeasureHistoryChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckMeasureHistoryChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckMeasureHistoryChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckMeasureHistoryChecksum
    target = MeasureHistoryTarget()

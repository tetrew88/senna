"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryAccessErrors.failedInspectMeasureHistory import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectMeasureHistory_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectMeasureHistory

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectMeasureHistory
    target = MeasureHistoryTarget()

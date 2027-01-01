"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryStateErrors.failedDisableMeasureHistory import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisableMeasureHistory_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisableMeasureHistory

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisableMeasureHistory
    target = MeasureHistoryTarget()

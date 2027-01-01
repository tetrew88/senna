"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryStateErrors.failedActivateMeasureHistory import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateMeasureHistory_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateMeasureHistory

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateMeasureHistory
    target = MeasureHistoryTarget()

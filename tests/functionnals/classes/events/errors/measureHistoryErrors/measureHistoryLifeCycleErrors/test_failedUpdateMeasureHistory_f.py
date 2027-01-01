"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryLifeCycleErrors.failedUpdateMeasureHistory import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateMeasureHistory_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateMeasureHistory

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateMeasureHistory
    target = MeasureHistoryTarget()

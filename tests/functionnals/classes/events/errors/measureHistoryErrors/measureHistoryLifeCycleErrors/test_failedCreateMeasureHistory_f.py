"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryLifeCycleErrors.failedCreateMeasureHistory import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateMeasureHistory_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateMeasureHistory

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateMeasureHistory
    target = MeasureHistoryTarget()

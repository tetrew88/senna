"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryLifeCycleErrors.failedInitializeMeasureHistory import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializeMeasureHistory_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializeMeasureHistory

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializeMeasureHistory
    target = MeasureHistoryTarget()

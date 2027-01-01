"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryLifeCycleErrors.failedCloneMeasureHistory import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneMeasureHistory_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneMeasureHistory

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneMeasureHistory
    target = MeasureHistoryTarget()

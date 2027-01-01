"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryLifeCycleErrors.failedCloneMeasureHistory import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneMeasureHistory_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneMeasureHistory

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneMeasureHistory
    target = MeasureHistoryTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryOperationEvents.measureHistoryCleaned import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureHistoryCleaned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureHistoryCleaned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureHistoryCleaned
    target = MeasureHistoryTarget()

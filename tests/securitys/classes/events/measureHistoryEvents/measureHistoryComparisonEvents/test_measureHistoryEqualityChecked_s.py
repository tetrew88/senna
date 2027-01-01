"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryComparisonEvents.measureHistoryEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureHistoryEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureHistoryEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureHistoryEqualityChecked
    target = MeasureHistoryTarget()

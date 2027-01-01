"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryComparisonEvents.measureHistoryDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureHistoryDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureHistoryDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureHistoryDiffChecked
    target = MeasureHistoryTarget()

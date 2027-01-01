"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryComparisonEvents.measureHistoryComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureHistoryComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureHistoryComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureHistoryComparisonEvent
    target = MeasureHistoryTarget()

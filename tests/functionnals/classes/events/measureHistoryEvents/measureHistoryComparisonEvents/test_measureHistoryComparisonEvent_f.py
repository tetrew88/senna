"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryComparisonEvents.measureHistoryComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureHistoryComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureHistoryComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureHistoryComparisonEvent
    target = MeasureHistoryTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryComparisonEvents.measureHistoryDiffChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureHistoryDiffChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureHistoryDiffChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureHistoryDiffChecked
    target = MeasureHistoryTarget()

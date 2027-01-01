"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryComparisonEvents.measureHistoryEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureHistoryEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureHistoryEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureHistoryEqualityChecked
    target = MeasureHistoryTarget()

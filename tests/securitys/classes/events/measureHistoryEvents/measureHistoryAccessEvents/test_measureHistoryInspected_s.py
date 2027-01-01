"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryAccessEvents.measureHistoryInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureHistoryInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureHistoryInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureHistoryInspected
    target = MeasureHistoryTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryStateEvents.measureHistoryUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureHistoryUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureHistoryUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureHistoryUnlocked
    target = MeasureHistoryTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryStateEvents.measureHistoryLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureHistoryLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureHistoryLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureHistoryLocked
    target = MeasureHistoryTarget()

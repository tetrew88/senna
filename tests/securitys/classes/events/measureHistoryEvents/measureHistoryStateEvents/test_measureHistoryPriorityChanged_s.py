"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryStateEvents.measureHistoryPriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureHistoryPriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureHistoryPriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureHistoryPriorityChanged
    target = MeasureHistoryTarget()

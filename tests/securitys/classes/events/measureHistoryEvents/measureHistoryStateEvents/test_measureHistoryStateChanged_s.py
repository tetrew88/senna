"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryStateEvents.measureHistoryStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureHistoryStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureHistoryStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureHistoryStateChanged
    target = MeasureHistoryTarget()

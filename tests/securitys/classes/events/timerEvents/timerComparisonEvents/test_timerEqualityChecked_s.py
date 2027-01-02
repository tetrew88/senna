"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerComparisonEvents.timerEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_timerEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the TimerEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = TimerEqualityChecked
    target = TimerTarget()

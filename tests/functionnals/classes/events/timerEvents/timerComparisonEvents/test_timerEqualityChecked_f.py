"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerComparisonEvents.timerEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_timerEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the TimerEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = TimerEqualityChecked
    target = TimerTarget()

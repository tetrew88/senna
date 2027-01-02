"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerComparisonEvents.timerDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_timerDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the TimerDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = TimerDiffChecked
    target = TimerTarget()

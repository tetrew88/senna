"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerComparisonEvents.timerComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_timerComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the TimerComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = TimerComparisonEvent
    target = TimerTarget()

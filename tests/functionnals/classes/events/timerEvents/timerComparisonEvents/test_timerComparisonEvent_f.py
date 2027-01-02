"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerComparisonEvents.timerComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_timerComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the TimerComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = TimerComparisonEvent
    target = TimerTarget()

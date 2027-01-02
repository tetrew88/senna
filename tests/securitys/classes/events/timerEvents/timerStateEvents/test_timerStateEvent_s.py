"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerStateEvents.timerStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_timerStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the TimerStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = TimerStateEvent
    target = TimerTarget()

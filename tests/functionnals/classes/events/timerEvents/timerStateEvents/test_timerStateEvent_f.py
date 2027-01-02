"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerStateEvents.timerStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_timerStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the TimerStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = TimerStateEvent
    target = TimerTarget()

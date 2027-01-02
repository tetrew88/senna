"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerLifeCycleEvents.timerLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_timerLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the TimerLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = TimerLifeCycleEvent
    target = TimerTarget()

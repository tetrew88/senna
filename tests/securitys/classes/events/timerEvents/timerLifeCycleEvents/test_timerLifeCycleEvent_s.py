"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerLifeCycleEvents.timerLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_timerLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the TimerLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = TimerLifeCycleEvent
    target = TimerTarget()

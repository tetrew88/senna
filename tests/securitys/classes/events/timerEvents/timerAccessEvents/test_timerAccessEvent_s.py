"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerAccessEvents.timerAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_timerAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the TimerAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = TimerAccessEvent
    target = TimerTarget()

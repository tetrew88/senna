"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_timerEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the TimerEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = TimerEvent
    target = TimerTarget()

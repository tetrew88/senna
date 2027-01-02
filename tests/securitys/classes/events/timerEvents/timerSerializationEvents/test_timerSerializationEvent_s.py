"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerSerializationEvents.timerSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_timerSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the TimerSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = TimerSerializationEvent
    target = TimerTarget()

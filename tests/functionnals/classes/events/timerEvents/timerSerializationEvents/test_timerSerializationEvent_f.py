"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerSerializationEvents.timerSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_timerSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the TimerSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = TimerSerializationEvent
    target = TimerTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerSerializationEvents.timerSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_timerSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the TimerSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = TimerSerialized
    target = TimerTarget()

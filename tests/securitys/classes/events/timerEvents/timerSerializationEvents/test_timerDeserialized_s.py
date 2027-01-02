"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerSerializationEvents.timerDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_timerDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the TimerDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = TimerDeserialized
    target = TimerTarget()

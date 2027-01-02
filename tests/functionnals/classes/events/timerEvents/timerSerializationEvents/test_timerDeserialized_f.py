"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerSerializationEvents.timerDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_timerDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the TimerDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = TimerDeserialized
    target = TimerTarget()

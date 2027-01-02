"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerSerializationEvents.timerSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_timerSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the TimerSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = TimerSerialized
    target = TimerTarget()

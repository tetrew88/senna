"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerAccessEvents.timerAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_timerAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the TimerAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = TimerAccessEvent
    target = TimerTarget()

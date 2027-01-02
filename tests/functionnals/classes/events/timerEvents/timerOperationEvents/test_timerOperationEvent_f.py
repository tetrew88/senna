"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerOperationEvents.timerOperationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_timerOperationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the TimerOperationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = TimerOperationEvent
    target = TimerTarget()

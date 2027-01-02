"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerOperationEvents.timerOperationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_timerOperationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the TimerOperationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = TimerOperationEvent
    target = TimerTarget()

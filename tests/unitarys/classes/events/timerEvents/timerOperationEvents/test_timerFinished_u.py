"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerOperationEvents.timerFinished import *
from tests.commons.commonTargetEventTests_u import *

class Test_timerFinished_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the TimerFinished

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = TimerFinished
    target = TimerTarget()
    mothers = (TimerOperationEvent,)
    defaultValues = {
        "timerAction": "finish",
        "eventType": "timerOperationEvent",
        "event": "timer finished",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of timer finished event",
        "classDescription": "class contained all basic information/functinality of a timer finished event"
    }

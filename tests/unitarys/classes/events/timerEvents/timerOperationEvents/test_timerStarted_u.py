"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerOperationEvents.timerStarted import *
from tests.commons.commonTargetEventTests_u import *

class Test_timerStarted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the TimerStarted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = TimerStarted
    target = TimerTarget()
    mothers = (TimerOperationEvent,)
    defaultValues = {
        "timerAction": "start",
        "eventType": "timerOperationEvent",
        "event": "timer started",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of timer started event",
        "classDescription": "class contained all basic information/functinality of a timer started event"
    }

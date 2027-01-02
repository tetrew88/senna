"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerStateEvents.timerStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_timerStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the TimerStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = TimerStateEvent
    target = TimerTarget()
    mothers = (ClassStateEvent, TimerEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "timerStateEvent",
        "event": "timer state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of timer state event",
        "classDescription": "class contained all basic information/functinality of a timer state event"
    }

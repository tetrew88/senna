"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerStateEvents.timerStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_timerStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the TimerStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = TimerStateChanged
    target = TimerTarget()
    mothers = (TimerStateEvent,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "timerStateEvent",
        "event": "timer state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of timer state changed event",
        "classDescription": "class contained all basic information/functinality of a timer state changed event"
    }

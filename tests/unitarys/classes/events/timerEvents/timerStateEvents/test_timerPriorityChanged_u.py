"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerStateEvents.timerPriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_timerPriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the TimerPriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = TimerPriorityChanged
    target = TimerTarget()
    mothers = (TimerStateChanged,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "timerStateEvent",
        "event": "timer priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of timer priority changed event",
        "classDescription": "class contained all basic information/functinality of a timer priority changed event"
    }

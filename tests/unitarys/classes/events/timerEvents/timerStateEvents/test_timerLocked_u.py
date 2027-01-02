"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerStateEvents.timerLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_timerLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the TimerLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = TimerLocked
    target = TimerTarget()
    mothers = (TimerStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "timerStateEvent",
        "event": "timer locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of timer locked event",
        "classDescription": "class contained all basic information/functinality of a timer locked event"
    }

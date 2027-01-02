"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerStateEvents.timerUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_timerUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the TimerUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = TimerUnlocked
    target = TimerTarget()
    mothers = (TimerStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "timerStateEvent",
        "event": "timer unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of timer unlocked event",
        "classDescription": "class contained all basic information/functinality of a timer unlocked event"
    }

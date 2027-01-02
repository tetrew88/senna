"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerStateEvents.timerDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_timerDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the TimerDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = TimerDisabled
    target = TimerTarget()
    mothers = (TimerStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "timerStateEvent",
        "event": "timer disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of timer disabled event",
        "classDescription": "class contained all basic information/functinality of a timer disabled event"
    }

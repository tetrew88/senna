"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerStateEvents.timerActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_timerActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the TimerActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = TimerActivated
    target = TimerTarget()
    mothers = (TimerStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "timerStateEvent",
        "event": "timer activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of timer activated event",
        "classDescription": "class contained all basic information/functinality of a timer activated event"
    }

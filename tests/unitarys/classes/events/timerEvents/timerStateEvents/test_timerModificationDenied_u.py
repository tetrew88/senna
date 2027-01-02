"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerStateEvents.timerModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_timerModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the TimerModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = TimerModificationDenied
    target = TimerTarget()
    mothers = (TimerStateEvent,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "timerStateEvent",
        "event": "timer modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of timer modification denied event",
        "classDescription": "class contained all basic information/functinality of a timer modification denied event"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerOperationEvents.timerResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_timerResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the TimerResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = TimerResetted
    target = TimerTarget()
    mothers = (TimerOperationEvent,)
    defaultValues = {
        "timerAction": "reset",
        "eventType": "timerOperationEvent",
        "event": "timer resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of timer resetted event",
        "classDescription": "class contained all basic information/functinality of a timer resetted event"
    }

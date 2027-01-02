"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerOperationEvents.timerPaused import *
from tests.commons.commonTargetEventTests_u import *

class Test_timerPaused_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the TimerPaused

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = TimerPaused
    target = TimerTarget()
    mothers = (TimerOperationEvent,)
    defaultValues = {
        "timerAction": "pause",
        "eventType": "timerOperationEvent",
        "event": "timer paused",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of timer paused event",
        "classDescription": "class contained all basic information/functinality of a timer paused event"
    }

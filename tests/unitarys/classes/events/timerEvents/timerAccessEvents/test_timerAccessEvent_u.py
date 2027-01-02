"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerAccessEvents.timerAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_timerAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the TimerAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = TimerAccessEvent
    target = TimerTarget()
    mothers = (ClassAccessEvent, TimerEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "timerAccessEvent",
        "event": "timer access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of timer access event",
        "classDescription": "class contained all basic information/functinality of a timer access event"
    }

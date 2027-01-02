"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerOperationEvents.timerOperationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_timerOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the TimerOperationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = TimerOperationEvent
    target = TimerTarget()
    mothers = (TimerEvent,)
    defaultValues = {
        "timerAction": "",
        "eventType": "timerOperationEvent",
        "event": "timer operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of timer operation event",
        "classDescription": "class contained all basic information/functinality of all timer operation event of the core"
    }

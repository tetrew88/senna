"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_timerEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the TimerEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = TimerEvent
    target = TimerTarget()
    mothers = (ClassEvent,)
    defaultValues = {
        "eventType": "timerEvent",
        "event": "timer event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of timer event",
        "classDescription": "class contained all basic information/functinality of all timer event of the core"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerAccessEvents.timerInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_timerInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the TimerInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = TimerInspected
    target = TimerTarget()
    mothers = (TimerAccessEvent,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "timerAccessEvent",
        "event": "timer inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of timer inspected event",
        "classDescription": "class contained all basic information/functinality of a timer inspected event"
    }

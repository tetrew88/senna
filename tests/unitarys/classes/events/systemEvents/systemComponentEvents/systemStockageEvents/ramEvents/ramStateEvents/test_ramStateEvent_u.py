"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStateEvents.ramStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_ramStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RamStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RamStateEvent
    target = RamTarget()
    mothers = (SystemStockageStateEvent, RamEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "ramStateEvent",
        "event": "ram state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of ram state event",
        "classDescription": "class contained all basic information/functinality of a ram state event"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStateEvents.ramStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_ramStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RamStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RamStateChanged
    target = RamTarget()
    mothers = (SystemStockageStateChanged, RamStateEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "ramStateEvent",
        "event": "ram state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of ram state changed event",
        "classDescription": "class contained all basic information/functinality of a ram state changed event"
    }

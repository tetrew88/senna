"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStateEvents.ramPriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_ramPriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RamPriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RamPriorityChanged
    target = RamTarget()
    mothers = (SystemStockagePriorityChanged, RamStateChanged)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "ramStateEvent",
        "event": "ram priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of ram priority changed event",
        "classDescription": "class contained all basic information/functinality of a ram priority changed event"
    }

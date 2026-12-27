"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStateEvents.ramAlmostFull import *
from tests.commons.commonTargetEventTests_u import *

class Test_ramAlmostFull_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RamAlmostFull

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RamAlmostFull
    target = RamTarget()
    mothers = (SystemStockageAlmostFull, RamStateEvent)
    defaultValues = {
        "stateName": "stockageUsagePercentage",
        "oldState": "",
        "newState": "",
        "eventType": "ramStateEvent",
        "event": "ram almost full",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of ram almost full event",
        "classDescription": "class contained all basic information/functinality of a ram almost full event"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStateEvents.ramUsageNormalized import *
from tests.commons.commonTargetEventTests_u import *

class Test_ramUsageNormalized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RamUsageNormalized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RamUsageNormalized
    target = RamTarget()
    mothers = (SystemStockageUsageNormalized, RamStateEvent)
    defaultValues = {
        "stateName": "stockageUsagePercentage",
        "oldState": "",
        "newState": "",
        "eventType": "ramStateEvent",
        "event": "ram usage normalized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of ram usage normalized event",
        "classDescription": "class contained all basic information/functinality of a ram usage normalized event"
    }

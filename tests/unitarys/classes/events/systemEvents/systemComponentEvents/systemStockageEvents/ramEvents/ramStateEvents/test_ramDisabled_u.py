"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStateEvents.ramDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_ramDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RamDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RamDisabled
    target = RamTarget()
    mothers = (SystemStockageDisabled, RamStateChanged)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "ramStateEvent",
        "event": "ram disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of ram disabled event",
        "classDescription": "class contained all basic information/functinality of a ram disabled event"
    }

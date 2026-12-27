"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStateEvents.ramUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_ramUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RamUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RamUnlocked
    target = RamTarget()
    mothers = (SystemStockageUnlocked, RamStateChanged)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "ramStateEvent",
        "event": "ram unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of ram unlocked event",
        "classDescription": "class contained all basic information/functinality of a ram unlocked event"
    }

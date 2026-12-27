"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStateEvents.ramLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_ramLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RamLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RamLocked
    target = RamTarget()
    mothers = (SystemStockageLocked, RamStateChanged)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "ramStateEvent",
        "event": "ram locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of ram locked event",
        "classDescription": "class contained all basic information/functinality of a ram locked event"
    }

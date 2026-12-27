"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStateEvents.ramConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_ramConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RamConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RamConformityChecked
    target = RamTarget()
    mothers = (SystemStockageConformityChecked, RamStateChanged)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "ramStateEvent",
        "event": "ram conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of ram conformity checked event",
        "classDescription": "class contained all basic information/functinality of a ram conformity checked event"
    }

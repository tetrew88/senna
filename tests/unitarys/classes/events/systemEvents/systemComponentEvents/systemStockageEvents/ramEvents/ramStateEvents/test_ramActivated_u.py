"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStateEvents.ramActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_ramActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RamActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RamActivated
    target = RamTarget()
    mothers = (SystemStockageActivated, RamStateChanged)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "ramStateEvent",
        "event": "ram activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of ram activated event",
        "classDescription": "class contained all basic information/functinality of a ram activated event"
    }

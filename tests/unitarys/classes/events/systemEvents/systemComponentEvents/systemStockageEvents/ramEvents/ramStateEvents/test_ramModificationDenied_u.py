"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStateEvents.ramModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_ramModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RamModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RamModificationDenied
    target = RamTarget()
    mothers = (SystemStockageModificationDenied, RamStateEvent)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "ramStateEvent",
        "event": "ram modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of ram modification denied event",
        "classDescription": "class contained all basic information/functinality of a ram modification denied event"
    }

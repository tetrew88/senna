"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramAccessEvents.ramAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_ramAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RamAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RamAccessEvent
    target = RamTarget()
    mothers = (SystemStockageAccessEvent, RamEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "ramAccessEvent",
        "event": "ram access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of ram access event",
        "classDescription": "class contained all basic information/functinality of a ram access event"
    }

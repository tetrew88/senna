"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramAccessEvents.ramInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_ramInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RamInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RamInspected
    target = RamTarget()
    mothers = (SystemStockageInspected, RamAccessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "ramAccessEvent",
        "event": "ram inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of ram inspected event",
        "classDescription": "class contained all basic information/functinality of a ram inspected event"
    }

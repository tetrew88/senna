"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageAccessEvents.systemStockageInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemStockageInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemStockageInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemStockageInspected
    target = SystemStockageTarget()
    mothers = (SystemComponentInspected, FolderInspected, SystemStockageAccessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "systemStockageAccessEvent",
        "event": "system stockage inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system stockage inspected event",
        "classDescription": "class contained all basic information/functinality of a system stockage inspected event"
    }

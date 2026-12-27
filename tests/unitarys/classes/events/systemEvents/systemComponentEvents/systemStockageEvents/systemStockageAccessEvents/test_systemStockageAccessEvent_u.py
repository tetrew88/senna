"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageAccessEvents.systemStockageAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemStockageAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemStockageAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemStockageAccessEvent
    target = SystemStockageTarget()
    mothers = (SystemComponentAccessEvent, FolderAccessEvent, SystemStockageEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "systemStockageAccessEvent",
        "event": "system stockage access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system stockage access event",
        "classDescription": "class contained all basic information/functinality of a system stockage access event"
    }

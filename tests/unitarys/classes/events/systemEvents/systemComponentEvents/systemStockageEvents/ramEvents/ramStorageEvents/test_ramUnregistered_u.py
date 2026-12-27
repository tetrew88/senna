"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStorageEvents.ramUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_ramUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RamUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RamUnregistered
    target = RamTarget()
    mothers = (SystemStockageUnregistered, RamStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "ramStorageEvent",
        "event": "ram unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of ram unregistered event",
        "classDescription": "class contained all basic information/functinality of a ram unregistered event"
    }

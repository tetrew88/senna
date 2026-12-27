"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStorageEvents.ramStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_ramStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RamStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RamStorageEvent
    target = RamTarget()
    mothers = (SystemStockageStorageEvent, RamEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "ramStorageEvent",
        "event": "ram storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of ram storage event",
        "classDescription": "class contained all basic information/functinality of a ram storage event"
    }

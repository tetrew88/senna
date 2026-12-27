"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageStorageEvents.systemStockageStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemStockageStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemStockageStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemStockageStorageEvent
    target = SystemStockageTarget()
    mothers = (SystemComponentStorageEvent, FolderStorageEvent, SystemStockageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "systemStockageStorageEvent",
        "event": "system stockage storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system stockage storage event",
        "classDescription": "class contained all basic information/functinality of a system stockage storage event"
    }

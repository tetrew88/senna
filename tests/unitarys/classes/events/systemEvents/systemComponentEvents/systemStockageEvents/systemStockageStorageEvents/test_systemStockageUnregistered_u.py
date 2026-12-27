"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageStorageEvents.systemStockageUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemStockageUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemStockageUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemStockageUnregistered
    target = SystemStockageTarget()
    mothers = (SystemComponentUnregistered, FolderUnregistered, SystemStockageStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "systemStockageStorageEvent",
        "event": "system stockage unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system stockage unregistered event",
        "classDescription": "class contained all basic information/functinality of a system stockage unregistered event"
    }

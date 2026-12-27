"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageStorageEvents.systemStockageLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemStockageLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemStockageLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemStockageLoaded
    target = SystemStockageTarget()
    mothers = (SystemComponentLoaded, FolderLoaded, SystemStockageStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "systemStockageStorageEvent",
        "event": "system stockage loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system stockage loaded event",
        "classDescription": "class contained all basic information/functinality of a system stockage loaded event"
    }

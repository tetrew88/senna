"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageStorageEvents.systemStockageSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemStockageSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemStockageSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemStockageSaved
    target = SystemStockageTarget()
    mothers = (SystemComponentSaved, FolderSaved, SystemStockageStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "systemStockageStorageEvent",
        "event": "system stockage saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system stockage saved event",
        "classDescription": "class contained all basic information/functinality of a system stockage saved event"
    }

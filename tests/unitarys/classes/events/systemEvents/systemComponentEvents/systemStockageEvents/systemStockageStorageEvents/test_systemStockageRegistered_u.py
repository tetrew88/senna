"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageStorageEvents.systemStockageRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemStockageRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemStockageRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemStockageRegistered
    target = SystemStockageTarget()
    mothers = (SystemComponentRegistered, FolderRegistered, SystemStockageStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "systemStockageStorageEvent",
        "event": "system stockage registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system stockage registered event",
        "classDescription": "class contained all basic information/functinality of a system stockage registered event"
    }

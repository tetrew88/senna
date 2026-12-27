"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStorageEvents.ramLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_ramLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RamLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RamLoaded
    target = RamTarget()
    mothers = (SystemStockageLoaded, RamStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "ramStorageEvent",
        "event": "ram loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of ram loaded event",
        "classDescription": "class contained all basic information/functinality of a ram loaded event"
    }

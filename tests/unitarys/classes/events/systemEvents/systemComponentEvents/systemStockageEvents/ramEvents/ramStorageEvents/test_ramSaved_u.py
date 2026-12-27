"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStorageEvents.ramSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_ramSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RamSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RamSaved
    target = RamTarget()
    mothers = (SystemStockageSaved, RamStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "ramStorageEvent",
        "event": "ram saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of ram saved event",
        "classDescription": "class contained all basic information/functinality of a ram saved event"
    }

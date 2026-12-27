"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStorageEvents.ramRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_ramRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RamRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RamRegistered
    target = RamTarget()
    mothers = (SystemStockageRegistered, RamStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "ramStorageEvent",
        "event": "ram registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of ram registered event",
        "classDescription": "class contained all basic information/functinality of a ram registered event"
    }

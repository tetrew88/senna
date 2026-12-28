"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modStorageEvents.modStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_modStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModStorageEvent
    target = ModTarget()
    mothers = (ClassStorageEvent, ModEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "modStorageEvent",
        "event": "mod storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod storage event",
        "classDescription": "class contained all basic information/functinality of a mod storage event"
    }

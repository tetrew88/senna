"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modStorageEvents.modSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_modSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModSaved
    target = ModTarget()
    mothers = (ModStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "modStorageEvent",
        "event": "mod saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod saved event",
        "classDescription": "class contained all basic information/functinality of a mod saved event"
    }

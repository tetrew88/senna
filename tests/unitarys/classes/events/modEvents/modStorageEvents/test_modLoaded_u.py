"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modStorageEvents.modLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_modLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModLoaded
    target = ModTarget()
    mothers = (ModStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "modStorageEvent",
        "event": "mod loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod loaded event",
        "classDescription": "class contained all basic information/functinality of a mod loaded event"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modStorageEvents.modRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_modRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModRegistered
    target = ModTarget()
    mothers = (ModStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "modStorageEvent",
        "event": "mod registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod registered event",
        "classDescription": "class contained all basic information/functinality of a mod registered event"
    }

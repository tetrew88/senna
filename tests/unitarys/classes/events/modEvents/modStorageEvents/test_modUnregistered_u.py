"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modStorageEvents.modUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_modUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModUnregistered
    target = ModTarget()
    mothers = (ModStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "modStorageEvent",
        "event": "mod unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod unregistered event",
        "classDescription": "class contained all basic information/functinality of a mod unregistered event"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemStorageEvents.systemUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemUnregistered
    target = SystemTarget()
    mothers = (SystemStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "systemStorageEvent",
        "event": "system unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system unregistered event",
        "classDescription": "class contained all basic information/functinality of a system unregistered event"
    }

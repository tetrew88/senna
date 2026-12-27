"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemStorageEvents.systemSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemSaved
    target = SystemTarget()
    mothers = (SystemStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "systemStorageEvent",
        "event": "system saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system saved event",
        "classDescription": "class contained all basic information/functinality of a system saved event"
    }

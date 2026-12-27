"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemStorageEvents.systemStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemStorageEvent
    target = SystemTarget()
    mothers = (ClassStorageEvent, SystemEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "systemStorageEvent",
        "event": "system storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system storage event",
        "classDescription": "class contained all basic information/functinality of a system storage event"
    }

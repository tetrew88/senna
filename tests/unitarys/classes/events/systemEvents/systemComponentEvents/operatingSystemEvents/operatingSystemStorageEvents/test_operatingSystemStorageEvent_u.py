"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemStorageEvents.operatingSystemStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_operatingSystemStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the OperatingSystemStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = OperatingSystemStorageEvent
    target = OperatingSystemTarget()
    mothers = (SystemComponentStorageEvent, OperatingSystemEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "operatingSystemStorageEvent",
        "event": "operating system storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of operating system storage event",
        "classDescription": "class contained all basic information/functinality of an operating system storage event"
    }

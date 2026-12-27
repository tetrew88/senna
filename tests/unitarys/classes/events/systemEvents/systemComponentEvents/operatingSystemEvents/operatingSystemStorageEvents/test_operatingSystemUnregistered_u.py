"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemStorageEvents.operatingSystemUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_operatingSystemUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the OperatingSystemUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = OperatingSystemUnregistered
    target = OperatingSystemTarget()
    mothers = (SystemComponentUnregistered, OperatingSystemStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "operatingSystemStorageEvent",
        "event": "operating system unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of operating system unregistered event",
        "classDescription": "class contained all basic information/functinality of an operating system unregistered event"
    }

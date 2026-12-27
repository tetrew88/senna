"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemStorageEvents.operatingSystemSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_operatingSystemSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the OperatingSystemSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = OperatingSystemSaved
    target = OperatingSystemTarget()
    mothers = (SystemComponentSaved, OperatingSystemStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "operatingSystemStorageEvent",
        "event": "operating system saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of operating system saved event",
        "classDescription": "class contained all basic information/functinality of an operating system saved event"
    }

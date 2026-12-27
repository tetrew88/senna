"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemStorageEvents.operatingSystemLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_operatingSystemLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the OperatingSystemLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = OperatingSystemLoaded
    target = OperatingSystemTarget()
    mothers = (SystemComponentLoaded, OperatingSystemStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "operatingSystemStorageEvent",
        "event": "operating system loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of operating system loaded event",
        "classDescription": "class contained all basic information/functinality of an operating system loaded event"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemStorageEvents.operatingSystemRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_operatingSystemRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the OperatingSystemRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = OperatingSystemRegistered
    target = OperatingSystemTarget()
    mothers = (SystemComponentRegistered, OperatingSystemStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "operatingSystemStorageEvent",
        "event": "operating system registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of operating system registered event",
        "classDescription": "class contained all basic information/functinality of an operating system registered event"
    }

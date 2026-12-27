"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentStorageEvents.systemComponentStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemComponentStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemComponentStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemComponentStorageEvent
    target = SystemComponentTarget()
    mothers = (ClassStorageEvent, SystemComponentEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "systemComponentStorageEvent",
        "event": "system component storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system component storage event",
        "classDescription": "class contained all basic information/functinality of a system component storage event"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceStorageEvents.interfaceStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_interfaceStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InterfaceStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InterfaceStorageEvent
    target = InterfaceTarget()
    mothers = (ClassStorageEvent, InterfaceEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "interfaceStorageEvent",
        "event": "interface storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of interface storage event",
        "classDescription": "class contained all basic information/functinality of an interface storage event"
    }

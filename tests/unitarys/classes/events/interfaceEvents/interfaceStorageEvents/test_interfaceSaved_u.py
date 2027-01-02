"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceStorageEvents.interfaceSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_interfaceSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InterfaceSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InterfaceSaved
    target = InterfaceTarget()
    mothers = (InterfaceStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "interfaceStorageEvent",
        "event": "interface saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of interface saved event",
        "classDescription": "class contained all basic information/functinality of an interface saved event"
    }

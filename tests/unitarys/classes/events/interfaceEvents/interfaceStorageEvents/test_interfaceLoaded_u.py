"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceStorageEvents.interfaceLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_interfaceLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InterfaceLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InterfaceLoaded
    target = InterfaceTarget()
    mothers = (InterfaceStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "interfaceStorageEvent",
        "event": "interface loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of interface loaded event",
        "classDescription": "class contained all basic information/functinality of an interface loaded event"
    }

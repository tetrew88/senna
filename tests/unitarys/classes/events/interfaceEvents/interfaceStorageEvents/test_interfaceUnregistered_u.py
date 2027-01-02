"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceStorageEvents.interfaceUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_interfaceUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InterfaceUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InterfaceUnregistered
    target = InterfaceTarget()
    mothers = (InterfaceStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "interfaceStorageEvent",
        "event": "interface unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of interface unregistered event",
        "classDescription": "class contained all basic information/functinality of an interface unregistered event"
    }

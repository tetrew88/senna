"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceStorageEvents.interfaceRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_interfaceRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InterfaceRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InterfaceRegistered
    target = InterfaceTarget()
    mothers = (InterfaceStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "interfaceStorageEvent",
        "event": "interface registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of interface registered event",
        "classDescription": "class contained all basic information/functinality of an interface registered event"
    }

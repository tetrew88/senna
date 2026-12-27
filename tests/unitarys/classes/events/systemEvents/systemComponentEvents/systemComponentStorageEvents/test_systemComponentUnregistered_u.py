"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentStorageEvents.systemComponentUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemComponentUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemComponentUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemComponentUnregistered
    target = SystemComponentTarget()
    mothers = (SystemComponentStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "systemComponentStorageEvent",
        "event": "system component unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system component unregistered event",
        "classDescription": "class contained all basic information/functinality of a system component unregistered event"
    }

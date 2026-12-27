"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostStorageEvents.sennaHostUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaHostUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaHostUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaHostUnregistered
    target = SennaHostTarget()
    mothers = (HostUnregistered, SennaHostStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "sennaHostStorageEvent",
        "event": "senna host unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna host unregistered event",
        "classDescription": "class contained all basic information/functinality of a senna host unregistered event"
    }

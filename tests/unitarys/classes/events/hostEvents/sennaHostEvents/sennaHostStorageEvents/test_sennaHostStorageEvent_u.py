"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostStorageEvents.sennaHostStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaHostStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaHostStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaHostStorageEvent
    target = SennaHostTarget()
    mothers = (HostStorageEvent, SennaHostEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "sennaHostStorageEvent",
        "event": "senna host storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna host storage event",
        "classDescription": "class contained all basic information/functinality of a senna host storage event"
    }

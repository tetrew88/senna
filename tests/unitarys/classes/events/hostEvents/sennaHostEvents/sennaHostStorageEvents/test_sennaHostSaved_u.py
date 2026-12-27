"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostStorageEvents.sennaHostSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaHostSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaHostSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaHostSaved
    target = SennaHostTarget()
    mothers = (HostSaved, SennaHostStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "sennaHostStorageEvent",
        "event": "senna host saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna host saved event",
        "classDescription": "class contained all basic information/functinality of a senna host saved event"
    }

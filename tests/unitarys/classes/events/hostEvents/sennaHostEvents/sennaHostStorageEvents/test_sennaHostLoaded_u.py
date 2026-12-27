"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostStorageEvents.sennaHostLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaHostLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaHostLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaHostLoaded
    target = SennaHostTarget()
    mothers = (HostLoaded, SennaHostStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "sennaHostStorageEvent",
        "event": "senna host loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna host loaded event",
        "classDescription": "class contained all basic information/functinality of a senna host loaded event"
    }

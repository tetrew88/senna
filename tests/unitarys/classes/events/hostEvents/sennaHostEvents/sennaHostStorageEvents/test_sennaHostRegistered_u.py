"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostStorageEvents.sennaHostRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaHostRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaHostRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaHostRegistered
    target = SennaHostTarget()
    mothers = (HostRegistered, SennaHostStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "sennaHostStorageEvent",
        "event": "senna host registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna host registered event",
        "classDescription": "class contained all basic information/functinality of a senna host registered event"
    }

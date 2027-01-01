"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingStorageEvents.hostPairingRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostPairingRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostPairingRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostPairingRegistered
    target = HostPairingTarget()
    mothers = (HostPairingStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "hostPairingStorageEvent",
        "event": "host pairing registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host pairing registered event",
        "classDescription": "class contained all basic information/functinality of a host pairing registered event"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingStorageEvents.hostPairingLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostPairingLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostPairingLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostPairingLoaded
    target = HostPairingTarget()
    mothers = (HostPairingStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "hostPairingStorageEvent",
        "event": "host pairing loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host pairing loaded event",
        "classDescription": "class contained all basic information/functinality of a host pairing loaded event"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingStorageEvents.hostPairingStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostPairingStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostPairingStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostPairingStorageEvent
    target = HostPairingTarget()
    mothers = (ClassStorageEvent, HostPairingEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "hostPairingStorageEvent",
        "event": "host pairing storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host pairing storage event",
        "classDescription": "class contained all basic information/functinality of a host pairing storage event"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingStorageEvents.hostPairingUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostPairingUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostPairingUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostPairingUnregistered
    target = HostPairingTarget()
    mothers = (HostPairingStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "hostPairingStorageEvent",
        "event": "host pairing unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host pairing unregistered event",
        "classDescription": "class contained all basic information/functinality of a host pairing unregistered event"
    }

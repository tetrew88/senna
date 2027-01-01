"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingStorageEvents.hostPairingSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostPairingSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostPairingSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostPairingSaved
    target = HostPairingTarget()
    mothers = (HostPairingStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "hostPairingStorageEvent",
        "event": "host pairing saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host pairing saved event",
        "classDescription": "class contained all basic information/functinality of a host pairing saved event"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingStateEvents.hostPairingStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostPairingStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostPairingStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostPairingStateChanged
    target = HostPairingTarget()
    mothers = (HostPairingStateEvent,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "hostPairingStateEvent",
        "event": "host pairing state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host pairing state changed event",
        "classDescription": "class contained all basic information/functinality of a host pairing state changed event"
    }

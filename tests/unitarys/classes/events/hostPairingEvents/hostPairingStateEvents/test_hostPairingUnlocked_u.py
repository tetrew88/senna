"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingStateEvents.hostPairingUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostPairingUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostPairingUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostPairingUnlocked
    target = HostPairingTarget()
    mothers = (HostPairingStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "hostPairingStateEvent",
        "event": "host pairing unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host pairing unlocked event",
        "classDescription": "class contained all basic information/functinality of a host pairing unlocked event"
    }

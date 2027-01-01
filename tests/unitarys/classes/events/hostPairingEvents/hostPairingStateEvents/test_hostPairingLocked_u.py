"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingStateEvents.hostPairingLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostPairingLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostPairingLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostPairingLocked
    target = HostPairingTarget()
    mothers = (HostPairingStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "hostPairingStateEvent",
        "event": "host pairing locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host pairing locked event",
        "classDescription": "class contained all basic information/functinality of a host pairing locked event"
    }

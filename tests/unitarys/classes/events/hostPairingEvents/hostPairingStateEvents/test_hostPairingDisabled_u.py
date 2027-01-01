"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingStateEvents.hostPairingDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostPairingDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostPairingDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostPairingDisabled
    target = HostPairingTarget()
    mothers = (HostPairingStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "hostPairingStateEvent",
        "event": "host pairing disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host pairing disabled event",
        "classDescription": "class contained all basic information/functinality of a host pairing disabled event"
    }

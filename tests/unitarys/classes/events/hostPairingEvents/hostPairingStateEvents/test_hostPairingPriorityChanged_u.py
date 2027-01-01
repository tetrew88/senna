"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingStateEvents.hostPairingPriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostPairingPriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostPairingPriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostPairingPriorityChanged
    target = HostPairingTarget()
    mothers = (HostPairingStateChanged,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "hostPairingStateEvent",
        "event": "host pairing priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host pairing priority changed event",
        "classDescription": "class contained all basic information/functinality of a host pairing priority changed event"
    }

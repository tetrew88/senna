"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingOperationEvents.hostPairingStarted import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostPairingStarted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostPairingStarted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostPairingStarted
    target = HostPairingTarget()
    mothers = (HostPairingOperationEvent,)
    defaultValues = {
        "pairedHostName": "",
        "hostPairingAction": "start",
        "eventType": "hostPairingOperationEvent",
        "event": "host pairing started",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host pairing started event",
        "classDescription": "class contained all basic information/functinality of a host pairing started event"
    }

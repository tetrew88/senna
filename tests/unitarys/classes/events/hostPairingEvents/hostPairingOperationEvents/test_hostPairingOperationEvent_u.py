"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingOperationEvents.hostPairingOperationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostPairingOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostPairingOperationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostPairingOperationEvent
    target = HostPairingTarget()
    mothers = (HostPairingEvent,)
    defaultValues = {
        "pairedHostName": "",
        "hostPairingAction": "",
        "eventType": "hostPairingOperationEvent",
        "event": "host pairing operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host pairing operation event",
        "classDescription": "class contained all basic information/functinality of all host pairing operation event of the core"
    }

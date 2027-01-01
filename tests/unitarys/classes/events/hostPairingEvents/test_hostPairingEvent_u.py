"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostPairingEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostPairingEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostPairingEvent
    target = HostPairingTarget()
    mothers = (ClassEvent,)
    defaultValues = {
        "eventType": "hostPairingEvent",
        "event": "host pairing event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host pairing event",
        "classDescription": "class contained all basic information/functinality of all host pairing event of the core"
    }

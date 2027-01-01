"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingAccessEvents.hostPairingAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostPairingAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostPairingAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostPairingAccessEvent
    target = HostPairingTarget()
    mothers = (ClassAccessEvent, HostPairingEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "hostPairingAccessEvent",
        "event": "host pairing access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host pairing access event",
        "classDescription": "class contained all basic information/functinality of a host pairing access event"
    }

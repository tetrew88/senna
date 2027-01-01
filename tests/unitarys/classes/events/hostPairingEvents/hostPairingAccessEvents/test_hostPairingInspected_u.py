"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingAccessEvents.hostPairingInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostPairingInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostPairingInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostPairingInspected
    target = HostPairingTarget()
    mothers = (HostPairingAccessEvent,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "hostPairingAccessEvent",
        "event": "host pairing inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host pairing inspected event",
        "classDescription": "class contained all basic information/functinality of a host pairing inspected event"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingOperationEvents.hostPairingStopped import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostPairingStopped_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostPairingStopped

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostPairingStopped
    target = HostPairingTarget()
    mothers = (HostPairingOperationEvent,)
    defaultValues = {
        "pairedHostName": "",
        "hostPairingAction": "stop",
        "eventType": "hostPairingOperationEvent",
        "event": "host pairing stopped",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host pairing stopped event",
        "classDescription": "class contained all basic information/functinality of a host pairing stopped event"
    }

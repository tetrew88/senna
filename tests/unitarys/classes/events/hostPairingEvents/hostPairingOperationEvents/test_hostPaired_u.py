"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingOperationEvents.hostPaired import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostPaired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostPaired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostPaired
    target = HostPairingTarget()
    mothers = (HostPairingOperationEvent,)
    defaultValues = {
        "pairedHostName": "",
        "hostPairingAction": "pair",
        "eventType": "hostPairingOperationEvent",
        "event": "host paired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host paired event",
        "classDescription": "class contained all basic information/functinality of a host paired event"
    }

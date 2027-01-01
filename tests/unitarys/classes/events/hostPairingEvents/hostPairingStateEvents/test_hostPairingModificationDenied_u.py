"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingStateEvents.hostPairingModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostPairingModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostPairingModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostPairingModificationDenied
    target = HostPairingTarget()
    mothers = (HostPairingStateEvent,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "hostPairingStateEvent",
        "event": "host pairing modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of host pairing modification denied event",
        "classDescription": "class contained all basic information/functinality of a host pairing modification denied event"
    }

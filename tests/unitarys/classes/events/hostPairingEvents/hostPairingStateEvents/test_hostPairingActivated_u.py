"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingStateEvents.hostPairingActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostPairingActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostPairingActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostPairingActivated
    target = HostPairingTarget()
    mothers = (HostPairingStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "hostPairingStateEvent",
        "event": "host pairing activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host pairing activated event",
        "classDescription": "class contained all basic information/functinality of a host pairing activated event"
    }

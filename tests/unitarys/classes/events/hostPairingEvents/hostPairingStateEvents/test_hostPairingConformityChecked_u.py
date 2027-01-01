"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingStateEvents.hostPairingConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostPairingConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostPairingConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostPairingConformityChecked
    target = HostPairingTarget()
    mothers = (HostPairingStateChanged,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "hostPairingStateEvent",
        "event": "host pairing conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host pairing conformity checked event",
        "classDescription": "class contained all basic information/functinality of a host pairing conformity checked event"
    }

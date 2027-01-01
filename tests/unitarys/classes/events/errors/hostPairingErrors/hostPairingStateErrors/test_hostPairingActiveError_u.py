"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingStateErrors.hostPairingActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostPairingActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostPairingActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostPairingActiveError
    target = HostPairingTarget()
    mothers = (HostPairingStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "hostPairingStateError",
        "event": "host pairing active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of host pairing active error",
        "classDescription": "class contained all basic information/functinality of a host pairing active error"
    }

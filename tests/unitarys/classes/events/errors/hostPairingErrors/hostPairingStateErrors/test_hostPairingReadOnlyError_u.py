"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingStateErrors.hostPairingReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostPairingReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostPairingReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostPairingReadOnlyError
    target = HostPairingTarget()
    mothers = (HostPairingStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "hostPairingStateError",
        "event": "host pairing read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of host pairing read only error",
        "classDescription": "class contained all basic information/functinality of a host pairing read only error"
    }

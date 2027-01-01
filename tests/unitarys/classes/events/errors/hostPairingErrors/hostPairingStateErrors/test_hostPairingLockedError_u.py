"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingStateErrors.hostPairingLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostPairingLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostPairingLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostPairingLockedError
    target = HostPairingTarget()
    mothers = (HostPairingStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "hostPairingStateError",
        "event": "host pairing locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of host pairing locked error",
        "classDescription": "class contained all basic information/functinality of a host pairing locked error"
    }

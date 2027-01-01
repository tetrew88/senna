"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingStateErrors.hostPairingUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostPairingUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostPairingUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostPairingUnlockedError
    target = HostPairingTarget()
    mothers = (HostPairingStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "hostPairingStateError",
        "event": "host pairing unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of host pairing unlocked error",
        "classDescription": "class contained all basic information/functinality of a host pairing unlocked error"
    }

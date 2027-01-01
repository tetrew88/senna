"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingStateErrors.failedUnlockHostPairing import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockHostPairing_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockHostPairing

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockHostPairing
    target = HostPairingTarget()
    mothers = (HostPairingStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "hostPairingStateError",
        "event": "failed unlock host pairing",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock host pairing error",
        "classDescription": "class contained all basic information/functinality of a failed unlock host pairing error"
    }

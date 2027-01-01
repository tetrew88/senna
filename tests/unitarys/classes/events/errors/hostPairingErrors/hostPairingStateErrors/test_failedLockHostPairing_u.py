"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingStateErrors.failedLockHostPairing import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockHostPairing_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockHostPairing

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockHostPairing
    target = HostPairingTarget()
    mothers = (HostPairingStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "hostPairingStateError",
        "event": "failed lock host pairing",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock host pairing error",
        "classDescription": "class contained all basic information/functinality of a failed lock host pairing error"
    }

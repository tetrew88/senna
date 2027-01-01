"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingStateErrors.failedDisableHostPairing import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableHostPairing_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableHostPairing

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableHostPairing
    target = HostPairingTarget()
    mothers = (HostPairingStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "hostPairingStateError",
        "event": "failed disable host pairing",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable host pairing error",
        "classDescription": "class contained all basic information/functinality of a failed disable host pairing error"
    }

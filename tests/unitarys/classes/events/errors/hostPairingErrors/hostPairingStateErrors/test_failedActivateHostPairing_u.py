"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingStateErrors.failedActivateHostPairing import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateHostPairing_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateHostPairing

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateHostPairing
    target = HostPairingTarget()
    mothers = (HostPairingStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "hostPairingStateError",
        "event": "failed activate host pairing",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate host pairing error",
        "classDescription": "class contained all basic information/functinality of a failed activate host pairing error"
    }

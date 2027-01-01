"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingOperationErrors.failedStartHostPairing import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedStartHostPairing_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedStartHostPairing

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedStartHostPairing
    target = HostPairingTarget()
    mothers = (HostPairingOperationError,)
    defaultValues = {
        "pairedHostName": "",
        "hostPairingAction": "start",
        "eventType": "hostPairingOperationError",
        "event": "failed start host pairing",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed start host pairing error",
        "classDescription": "class contained all basic information/functinality of a failed start host pairing error"
    }

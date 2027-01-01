"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingOperationErrors.failedStopHostPairing import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedStopHostPairing_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedStopHostPairing

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedStopHostPairing
    target = HostPairingTarget()
    mothers = (HostPairingOperationError,)
    defaultValues = {
        "pairedHostName": "",
        "hostPairingAction": "stop",
        "eventType": "hostPairingOperationError",
        "event": "failed stop host pairing",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed stop host pairing error",
        "classDescription": "class contained all basic information/functinality of a failed stop host pairing error"
    }

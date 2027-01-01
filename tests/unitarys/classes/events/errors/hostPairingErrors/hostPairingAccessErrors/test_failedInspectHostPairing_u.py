"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingAccessErrors.failedInspectHostPairing import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectHostPairing_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectHostPairing

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectHostPairing
    target = HostPairingTarget()
    mothers = (HostPairingAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "hostPairingAccessError",
        "event": "failed inspect host pairing",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect host pairing error",
        "classDescription": "class contained all basic information/functinality of a failed inspect host pairing error"
    }

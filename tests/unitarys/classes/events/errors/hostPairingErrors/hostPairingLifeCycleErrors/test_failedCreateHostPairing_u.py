"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingLifeCycleErrors.failedCreateHostPairing import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateHostPairing_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateHostPairing

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateHostPairing
    target = HostPairingTarget()
    mothers = (HostPairingLifeCycleError,)
    defaultValues = {
        "eventType": "hostPairingLifeCycleError",
        "event": "failed create host pairing",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create host pairing error",
        "classDescription": "class contained all basic information/functinality of a failed create host pairing error"
    }

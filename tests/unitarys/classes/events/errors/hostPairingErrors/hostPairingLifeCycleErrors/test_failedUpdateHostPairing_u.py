"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingLifeCycleErrors.failedUpdateHostPairing import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateHostPairing_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateHostPairing

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateHostPairing
    target = HostPairingTarget()
    mothers = (HostPairingLifeCycleError,)
    defaultValues = {
        "eventType": "hostPairingLifeCycleError",
        "event": "failed update host pairing",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update host pairing error",
        "classDescription": "class contained all basic information/functinality of a failed update host pairing error"
    }

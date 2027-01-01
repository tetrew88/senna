"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingLifeCycleErrors.failedInitializeHostPairing import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeHostPairing_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeHostPairing

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeHostPairing
    target = HostPairingTarget()
    mothers = (HostPairingLifeCycleError,)
    defaultValues = {
        "eventType": "hostPairingLifeCycleError",
        "event": "failed initialize host pairing",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize host pairing error",
        "classDescription": "class contained all basic information/functinality of a failed initialize host pairing error"
    }

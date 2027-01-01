"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingLifeCycleErrors.failedCloneHostPairing import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneHostPairing_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneHostPairing

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneHostPairing
    target = HostPairingTarget()
    mothers = (HostPairingLifeCycleError,)
    defaultValues = {
        "eventType": "hostPairingLifeCycleError",
        "event": "failed clone host pairing",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone host pairing error",
        "classDescription": "class contained all basic information/functinality of a failed clone host pairing error"
    }

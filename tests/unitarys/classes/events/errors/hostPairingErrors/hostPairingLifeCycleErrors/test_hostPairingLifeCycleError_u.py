"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingLifeCycleErrors.hostPairingLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostPairingLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostPairingLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostPairingLifeCycleError
    target = HostPairingTarget()
    mothers = (ClassLifeCycleError, HostPairingError)
    defaultValues = {
        "eventType": "hostPairingLifeCycleError",
        "event": "host pairing life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of host pairing life cycle error",
        "classDescription": "class contained all basic information/functinality of all host pairing life cycle error of the core"
    }

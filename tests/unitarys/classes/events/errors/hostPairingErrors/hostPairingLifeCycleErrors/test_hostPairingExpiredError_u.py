"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingLifeCycleErrors.hostPairingExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostPairingExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostPairingExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostPairingExpiredError
    target = HostPairingTarget()
    mothers = (HostPairingLifeCycleError,)
    defaultValues = {
        "eventType": "hostPairingLifeCycleError",
        "event": "host pairing expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of host pairing expired error",
        "classDescription": "class contained all basic information/functinality of a host pairing expired error"
    }

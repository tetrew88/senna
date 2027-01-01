"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingStateErrors.hostPairingInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostPairingInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostPairingInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostPairingInactiveError
    target = HostPairingTarget()
    mothers = (HostPairingStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "hostPairingStateError",
        "event": "host pairing inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of host pairing inactive error",
        "classDescription": "class contained all basic information/functinality of a host pairing inactive error"
    }

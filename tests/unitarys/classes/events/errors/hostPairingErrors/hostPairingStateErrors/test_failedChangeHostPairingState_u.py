"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingStateErrors.failedChangeHostPairingState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeHostPairingState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeHostPairingState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeHostPairingState
    target = HostPairingTarget()
    mothers = (HostPairingStateError,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "hostPairingStateError",
        "event": "failed change host pairing state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change host pairing state error",
        "classDescription": "class contained all basic information/functinality of a failed change host pairing state error"
    }

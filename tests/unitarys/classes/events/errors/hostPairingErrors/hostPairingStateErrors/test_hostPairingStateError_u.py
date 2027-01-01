"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingStateErrors.hostPairingStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostPairingStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostPairingStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostPairingStateError
    target = HostPairingTarget()
    mothers = (ClassStateError, HostPairingError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "hostPairingStateError",
        "event": "host pairing state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host pairing state error",
        "classDescription": "class contained all basic information/functinality of all host pairing state error of the core"
    }

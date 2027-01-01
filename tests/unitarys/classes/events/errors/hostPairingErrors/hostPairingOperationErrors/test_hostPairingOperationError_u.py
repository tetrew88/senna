"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingOperationErrors.hostPairingOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostPairingOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostPairingOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostPairingOperationError
    target = HostPairingTarget()
    mothers = (HostPairingOperationEvent, HostPairingError)
    defaultValues = {
        "pairedHostName": "",
        "hostPairingAction": "",
        "eventType": "hostPairingOperationError",
        "event": "host pairing operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host pairing operation error",
        "classDescription": "class contained all basic information/functinality of all host pairing operation error of the core"
    }

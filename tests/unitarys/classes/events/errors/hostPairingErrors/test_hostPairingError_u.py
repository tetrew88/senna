"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingError import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostPairingError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostPairingError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostPairingError
    target = HostPairingTarget()
    mothers = (HostPairingEvent, ClassError)
    defaultValues = {
        "eventType": "hostPairingError",
        "event": "host pairing error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host pairing error",
        "classDescription": "class contained all basic information/functinality of all host pairing error of the core"
    }

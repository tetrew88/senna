"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingOperationErrors.hostPairingCodeRefused import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostPairingCodeRefused_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostPairingCodeRefused

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostPairingCodeRefused
    target = HostPairingTarget()
    mothers = (HostPairingOperationError,)
    defaultValues = {
        "pairedHostName": "",
        "hostPairingAction": "pair",
        "eventType": "hostPairingOperationError",
        "event": "host pairing code refused",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of host pairing code refused error",
        "classDescription": "class contained all basic information/functinality of a host pairing code refused error"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingAccessErrors.hostPairingAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostPairingAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostPairingAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostPairingAccessError
    target = HostPairingTarget()
    mothers = (ClassAccessError, HostPairingError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "hostPairingAccessError",
        "event": "host pairing access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of host pairing access error",
        "classDescription": "class contained all basic information/functinality of all host pairing access error of the core"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingAccessErrors.hostPairingAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostPairingAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostPairingAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostPairingAccessDenied
    target = HostPairingTarget()
    mothers = (HostPairingAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "hostPairingAccessError",
        "event": "host pairing access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of host pairing access denied error",
        "classDescription": "class contained all basic information/functinality of a host pairing access denied error"
    }

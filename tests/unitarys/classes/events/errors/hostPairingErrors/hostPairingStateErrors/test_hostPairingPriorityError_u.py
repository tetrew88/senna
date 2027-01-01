"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingStateErrors.hostPairingPriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostPairingPriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostPairingPriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostPairingPriorityError
    target = HostPairingTarget()
    mothers = (HostPairingStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "hostPairingStateError",
        "event": "host pairing priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of host pairing priority error",
        "classDescription": "class contained all basic information/functinality of a host pairing priority error"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingStateErrors.failedChangeHostPairingPriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeHostPairingPriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeHostPairingPriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeHostPairingPriority
    target = HostPairingTarget()
    mothers = (HostPairingStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "hostPairingStateError",
        "event": "failed change host pairing priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change host pairing priority error",
        "classDescription": "class contained all basic information/functinality of a failed change host pairing priority error"
    }

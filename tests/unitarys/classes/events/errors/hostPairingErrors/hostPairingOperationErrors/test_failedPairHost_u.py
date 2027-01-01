"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingOperationErrors.failedPairHost import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedPairHost_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedPairHost

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedPairHost
    target = HostPairingTarget()
    mothers = (HostPairingOperationError,)
    defaultValues = {
        "pairedHostName": "",
        "hostPairingAction": "pair",
        "eventType": "hostPairingOperationError",
        "event": "failed pair host",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed pair host error",
        "classDescription": "class contained all basic information/functinality of a failed pair host error"
    }

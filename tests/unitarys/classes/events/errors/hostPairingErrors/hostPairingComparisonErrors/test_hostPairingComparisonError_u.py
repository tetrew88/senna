"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingComparisonErrors.hostPairingComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_hostPairingComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the HostPairingComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = HostPairingComparisonError
    target = HostPairingTarget()
    mothers = (ClassComparisonError, HostPairingError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "hostPairingComparisonError",
        "event": "host pairing comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of host pairing comparison error",
        "classDescription": "class contained all basic information/functinality of all host pairing comparison error of the core"
    }

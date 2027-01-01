"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingComparisonErrors.incompatibleHostPairingComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleHostPairingComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleHostPairingComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleHostPairingComparison
    target = HostPairingTarget()
    mothers = (HostPairingComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "hostPairingComparisonError",
        "event": "incompatible host pairing comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible host pairing comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible host pairing comparison error"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingComparisonErrors.failedCheckHostPairingEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckHostPairingEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckHostPairingEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckHostPairingEquality
    target = HostPairingTarget()
    mothers = (HostPairingComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "hostPairingComparisonError",
        "event": "failed check host pairing equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check host pairing equality error",
        "classDescription": "class contained all basic information/functinality of a failed check host pairing equality error"
    }

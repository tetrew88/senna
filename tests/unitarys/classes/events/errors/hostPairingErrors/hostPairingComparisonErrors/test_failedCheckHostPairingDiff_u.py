"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingComparisonErrors.failedCheckHostPairingDiff import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckHostPairingDiff_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckHostPairingDiff

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckHostPairingDiff
    target = HostPairingTarget()
    mothers = (HostPairingComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "hostPairingComparisonError",
        "event": "failed check host pairing diff",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check host pairing diff error",
        "classDescription": "class contained all basic information/functinality of a failed check host pairing diff error"
    }

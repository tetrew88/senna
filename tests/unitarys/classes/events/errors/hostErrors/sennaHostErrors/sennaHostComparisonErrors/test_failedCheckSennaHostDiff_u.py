"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostComparisonErrors.failedCheckSennaHostDiff import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckSennaHostDiff_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckSennaHostDiff

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckSennaHostDiff
    target = SennaHostTarget()
    mothers = (FailedCheckHostDiff, SennaHostComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "sennaHostComparisonError",
        "event": "failed check senna host diff",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check senna host diff error",
        "classDescription": "class contained all basic information/functinality of a failed check senna host diff error"
    }

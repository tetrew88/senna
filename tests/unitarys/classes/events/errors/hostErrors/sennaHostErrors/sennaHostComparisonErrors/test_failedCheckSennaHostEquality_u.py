"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostComparisonErrors.failedCheckSennaHostEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckSennaHostEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckSennaHostEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckSennaHostEquality
    target = SennaHostTarget()
    mothers = (FailedCheckHostEquality, SennaHostComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "sennaHostComparisonError",
        "event": "failed check senna host equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check senna host equality error",
        "classDescription": "class contained all basic information/functinality of a failed check senna host equality error"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessComparisonErrors.failedCheckSennaProcessEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckSennaProcessEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckSennaProcessEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckSennaProcessEquality
    target = SennaProcessTarget()
    mothers = (FailedCheckProcessEquality, SennaProcessComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "sennaProcessComparisonError",
        "event": "failed check senna process equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check senna process equality error",
        "classDescription": "class contained all basic information/functinality of a failed check senna process equality error"
    }

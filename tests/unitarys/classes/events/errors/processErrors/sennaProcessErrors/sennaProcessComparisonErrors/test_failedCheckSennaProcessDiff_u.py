"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessComparisonErrors.failedCheckSennaProcessDiff import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckSennaProcessDiff_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckSennaProcessDiff

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckSennaProcessDiff
    target = SennaProcessTarget()
    mothers = (FailedCheckProcessDiff, SennaProcessComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "sennaProcessComparisonError",
        "event": "failed check senna process diff",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check senna process diff error",
        "classDescription": "class contained all basic information/functinality of a failed check senna process diff error"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processComparisonErrors.failedCheckProcessEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckProcessEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckProcessEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckProcessEquality
    target = ProcessTarget()
    mothers = (ProcessComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "processComparisonError",
        "event": "failed check process equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check process equality error",
        "classDescription": "class contained all basic information/functinality of a failed check process equality error"
    }

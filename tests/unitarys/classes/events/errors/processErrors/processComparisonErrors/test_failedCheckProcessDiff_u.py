"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processComparisonErrors.failedCheckProcessDiff import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckProcessDiff_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckProcessDiff

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckProcessDiff
    target = ProcessTarget()
    mothers = (ProcessComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "processComparisonError",
        "event": "failed check process diff",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check process diff error",
        "classDescription": "class contained all basic information/functinality of a failed check process diff error"
    }

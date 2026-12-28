"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessComparisonErrors.failedCheckExternalProcessDiff import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckExternalProcessDiff_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckExternalProcessDiff

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckExternalProcessDiff
    target = ExternalProcessTarget()
    mothers = (FailedCheckProcessDiff, ExternalProcessComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "externalProcessComparisonError",
        "event": "failed check external process diff",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check external process diff error",
        "classDescription": "class contained all basic information/functinality of a failed check external process diff error"
    }

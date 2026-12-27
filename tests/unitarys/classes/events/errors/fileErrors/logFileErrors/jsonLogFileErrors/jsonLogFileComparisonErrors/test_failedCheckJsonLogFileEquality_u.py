"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileComparisonErrors.failedCheckJsonLogFileEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckJsonLogFileEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckJsonLogFileEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckJsonLogFileEquality
    target = JsonLogFileTarget()
    mothers = (FailedCheckJsonFileEquality, FailedCheckLogFileEquality, JsonLogFileComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "jsonLogFileComparisonError",
        "event": "failed check json log file equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check json log file equality error",
        "classDescription": "class contained all basic information/functinality of a failed check json log file equality error"
    }

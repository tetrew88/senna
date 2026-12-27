"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileComparisonErrors.failedCheckLogFileEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckLogFileEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckLogFileEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckLogFileEquality
    target = LogFileTarget()
    mothers = (FailedCheckFileEquality, LogFileComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "logFileComparisonError",
        "event": "failed check log file equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check log file equality error",
        "classDescription": "class contained all basic information/functinality of a failed check log file equality error"
    }

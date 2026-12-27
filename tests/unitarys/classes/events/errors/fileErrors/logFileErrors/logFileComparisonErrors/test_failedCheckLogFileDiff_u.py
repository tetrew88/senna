"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileComparisonErrors.failedCheckLogFileDiff import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckLogFileDiff_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckLogFileDiff

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckLogFileDiff
    target = LogFileTarget()
    mothers = (FailedCheckFileDiff, LogFileComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "logFileComparisonError",
        "event": "failed check log file diff",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check log file diff error",
        "classDescription": "class contained all basic information/functinality of a failed check log file diff error"
    }

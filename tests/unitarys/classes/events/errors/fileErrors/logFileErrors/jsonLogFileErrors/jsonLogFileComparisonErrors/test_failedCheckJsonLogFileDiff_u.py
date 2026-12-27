"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileComparisonErrors.failedCheckJsonLogFileDiff import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckJsonLogFileDiff_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckJsonLogFileDiff

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckJsonLogFileDiff
    target = JsonLogFileTarget()
    mothers = (FailedCheckJsonFileDiff, FailedCheckLogFileDiff, JsonLogFileComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "jsonLogFileComparisonError",
        "event": "failed check json log file diff",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check json log file diff error",
        "classDescription": "class contained all basic information/functinality of a failed check json log file diff error"
    }

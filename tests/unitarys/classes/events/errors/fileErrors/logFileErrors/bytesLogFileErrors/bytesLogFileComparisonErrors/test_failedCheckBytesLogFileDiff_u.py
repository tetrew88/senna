"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileComparisonErrors.failedCheckBytesLogFileDiff import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckBytesLogFileDiff_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckBytesLogFileDiff

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckBytesLogFileDiff
    target = BytesLogFileTarget()
    mothers = (FailedCheckBytesFileDiff, FailedCheckLogFileDiff, BytesLogFileComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "bytesLogFileComparisonError",
        "event": "failed check bytes log file diff",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check bytes log file diff error",
        "classDescription": "class contained all basic information/functinality of a failed check bytes log file diff error"
    }

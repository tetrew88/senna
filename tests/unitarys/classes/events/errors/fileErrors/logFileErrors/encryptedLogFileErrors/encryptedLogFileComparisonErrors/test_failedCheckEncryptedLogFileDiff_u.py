"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileComparisonErrors.failedCheckEncryptedLogFileDiff import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckEncryptedLogFileDiff_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckEncryptedLogFileDiff

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckEncryptedLogFileDiff
    target = EncryptedLogFileTarget()
    mothers = (FailedCheckEncryptedFileDiff, FailedCheckLogFileDiff, EncryptedLogFileComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "encryptedLogFileComparisonError",
        "event": "failed check encrypted log file diff",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check encrypted log file diff error",
        "classDescription": "class contained all basic information/functinality of a failed check encrypted log file diff error"
    }

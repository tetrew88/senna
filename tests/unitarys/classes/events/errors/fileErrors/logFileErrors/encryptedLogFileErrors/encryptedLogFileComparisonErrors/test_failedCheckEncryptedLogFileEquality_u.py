"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileComparisonErrors.failedCheckEncryptedLogFileEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckEncryptedLogFileEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckEncryptedLogFileEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckEncryptedLogFileEquality
    target = EncryptedLogFileTarget()
    mothers = (FailedCheckEncryptedFileEquality, FailedCheckLogFileEquality, EncryptedLogFileComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "encryptedLogFileComparisonError",
        "event": "failed check encrypted log file equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check encrypted log file equality error",
        "classDescription": "class contained all basic information/functinality of a failed check encrypted log file equality error"
    }

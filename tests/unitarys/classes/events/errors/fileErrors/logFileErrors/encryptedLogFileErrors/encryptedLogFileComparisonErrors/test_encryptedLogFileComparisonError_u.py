"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileComparisonErrors.encryptedLogFileComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_encryptedLogFileComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = EncryptedLogFileComparisonError
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileComparisonError, LogFileComparisonError, EncryptedLogFileError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "encryptedLogFileComparisonError",
        "event": "encrypted log file comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of encrypted log file comparison error",
        "classDescription": "class contained all basic information/functinality of all encrypted log file comparison error of the core"
    }

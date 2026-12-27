"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileComparisonErrors.incompatibleEncryptedLogFileComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleEncryptedLogFileComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleEncryptedLogFileComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleEncryptedLogFileComparison
    target = EncryptedLogFileTarget()
    mothers = (IncompatibleEncryptedFileComparison, IncompatibleLogFileComparison, EncryptedLogFileComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "encryptedLogFileComparisonError",
        "event": "incompatible encrypted log file comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible encrypted log file comparison error",
        "classDescription": "class contained all basic information/functinality of a incompatible encrypted log file comparison error"
    }

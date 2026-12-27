"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileComparisonErrors.failedCheckEncryptedFileEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckEncryptedFileEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckEncryptedFileEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckEncryptedFileEquality
    target = EncryptedFileTarget()
    mothers = (FailedCheckFileEquality, EncryptedFileComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "encryptedFileComparisonError",
        "event": "failed check encrypted file equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check encrypted file equality error",
        "classDescription": "class contained all basic information/functinality of a failed check encrypted file equality error"
    }

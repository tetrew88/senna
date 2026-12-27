"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileComparisonErrors.failedCheckEncryptedFileDiff import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckEncryptedFileDiff_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckEncryptedFileDiff

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckEncryptedFileDiff
    target = EncryptedFileTarget()
    mothers = (FailedCheckFileDiff, EncryptedFileComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "encryptedFileComparisonError",
        "event": "failed check encrypted file diff",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check encrypted file diff error",
        "classDescription": "class contained all basic information/functinality of a failed check encrypted file diff error"
    }

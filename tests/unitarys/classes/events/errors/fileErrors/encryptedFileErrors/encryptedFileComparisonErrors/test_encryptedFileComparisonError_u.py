"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileComparisonErrors.encryptedFileComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_encryptedFileComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = EncryptedFileComparisonError
    target = EncryptedFileTarget()
    mothers = (FileComparisonError, EncryptedFileError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "encryptedFileComparisonError",
        "event": "encrypted file comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of encrypted file comparison error",
        "classDescription": "class contained all basic information/functinality of all encrypted file comparison error of the core"
    }

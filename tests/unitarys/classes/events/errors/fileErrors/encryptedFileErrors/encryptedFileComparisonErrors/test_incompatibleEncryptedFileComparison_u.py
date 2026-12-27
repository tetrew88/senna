"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileComparisonErrors.incompatibleEncryptedFileComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleEncryptedFileComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleEncryptedFileComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleEncryptedFileComparison
    target = EncryptedFileTarget()
    mothers = (IncompatibleFileComparison, EncryptedFileComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "encryptedFileComparisonError",
        "event": "incompatible encrypted file comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible encrypted file comparison error",
        "classDescription": "class contained all basic information/functinality of a incompatible encrypted file comparison error"
    }

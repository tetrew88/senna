"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileComparisonErrors.incompatibleEncryptedConfigFileComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleEncryptedConfigFileComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleEncryptedConfigFileComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleEncryptedConfigFileComparison
    target = EncryptedConfigFileTarget()
    mothers = (IncompatibleEncryptedFileComparison, IncompatibleConfigFileComparison, EncryptedConfigFileComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "encryptedConfigFileComparisonError",
        "event": "incompatible encrypted config file comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible encrypted config file comparison error",
        "classDescription": "class contained all basic information/functinality of a incompatible encrypted config file comparison error"
    }

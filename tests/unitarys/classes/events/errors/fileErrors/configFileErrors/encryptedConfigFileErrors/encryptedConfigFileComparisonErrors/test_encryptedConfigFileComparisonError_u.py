"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileComparisonErrors.encryptedConfigFileComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_encryptedConfigFileComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = EncryptedConfigFileComparisonError
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileComparisonError, ConfigFileComparisonError, EncryptedConfigFileError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "encryptedConfigFileComparisonError",
        "event": "encrypted config file comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of encrypted config file comparison error",
        "classDescription": "class contained all basic information/functinality of all encrypted config file comparison error of the core"
    }

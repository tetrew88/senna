"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileComparisonErrors.failedCheckEncryptedConfigFileDiff import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckEncryptedConfigFileDiff_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckEncryptedConfigFileDiff

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckEncryptedConfigFileDiff
    target = EncryptedConfigFileTarget()
    mothers = (FailedCheckEncryptedFileDiff, FailedCheckConfigFileDiff, EncryptedConfigFileComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "encryptedConfigFileComparisonError",
        "event": "failed check encrypted config file diff",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check encrypted config file diff error",
        "classDescription": "class contained all basic information/functinality of a failed check encrypted config file diff error"
    }

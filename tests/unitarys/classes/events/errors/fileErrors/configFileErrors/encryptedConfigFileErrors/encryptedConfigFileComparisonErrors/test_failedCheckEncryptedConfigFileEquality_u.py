"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileComparisonErrors.failedCheckEncryptedConfigFileEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckEncryptedConfigFileEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckEncryptedConfigFileEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckEncryptedConfigFileEquality
    target = EncryptedConfigFileTarget()
    mothers = (FailedCheckEncryptedFileEquality, FailedCheckConfigFileEquality, EncryptedConfigFileComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "encryptedConfigFileComparisonError",
        "event": "failed check encrypted config file equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check encrypted config file equality error",
        "classDescription": "class contained all basic information/functinality of a failed check encrypted config file equality error"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileAccessErrors.encryptedConfigFileInformationErrors.failedCheckEncryptedConfigFileCompleteness import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckEncryptedConfigFileCompleteness_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckEncryptedConfigFileCompleteness

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckEncryptedConfigFileCompleteness
    target = EncryptedConfigFileTarget()
    mothers = (FailedCheckConfigFileCompleteness, EncryptedConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "encryptedConfigFileInformationError",
        "event": "failed check encrypted config file completeness",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check encrypted config file completeness error",
        "classDescription": "class contained all basic information/functinality of a failed check encrypted config file completeness error"
    }

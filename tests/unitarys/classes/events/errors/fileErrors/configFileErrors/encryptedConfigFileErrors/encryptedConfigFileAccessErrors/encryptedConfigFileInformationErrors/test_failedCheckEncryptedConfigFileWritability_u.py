"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileAccessErrors.encryptedConfigFileInformationErrors.failedCheckEncryptedConfigFileWritability import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckEncryptedConfigFileWritability_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckEncryptedConfigFileWritability

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckEncryptedConfigFileWritability
    target = EncryptedConfigFileTarget()
    mothers = (FailedCheckEncryptedFileWritability, FailedCheckConfigFileWritability, EncryptedConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "encryptedConfigFileInformationError",
        "event": "failed check encrypted config file writability",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check encrypted config file writability error",
        "classDescription": "class contained all basic information/functinality of a failed check encrypted config file writability error"
    }

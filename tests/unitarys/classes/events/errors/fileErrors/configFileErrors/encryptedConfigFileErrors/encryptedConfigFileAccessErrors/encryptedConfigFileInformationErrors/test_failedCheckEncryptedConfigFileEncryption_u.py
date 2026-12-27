"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileAccessErrors.encryptedConfigFileInformationErrors.failedCheckEncryptedConfigFileEncryption import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckEncryptedConfigFileEncryption_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckEncryptedConfigFileEncryption

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckEncryptedConfigFileEncryption
    target = EncryptedConfigFileTarget()
    mothers = (FailedCheckEncryptedFileEncryption, EncryptedConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "encryptedConfigFileInformationError",
        "event": "failed check encrypted config file encryption",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check encrypted config file encryption error",
        "classDescription": "class contained all basic information/functinality of a failed check encrypted config file encryption error"
    }

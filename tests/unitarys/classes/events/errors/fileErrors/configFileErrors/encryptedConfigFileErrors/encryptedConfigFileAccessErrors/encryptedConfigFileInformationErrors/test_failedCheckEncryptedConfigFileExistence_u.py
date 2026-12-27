"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileAccessErrors.encryptedConfigFileInformationErrors.failedCheckEncryptedConfigFileExistence import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckEncryptedConfigFileExistence_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckEncryptedConfigFileExistence

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckEncryptedConfigFileExistence
    target = EncryptedConfigFileTarget()
    mothers = (FailedCheckEncryptedFileExistence, FailedCheckConfigFileExistence, EncryptedConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "encryptedConfigFileInformationError",
        "event": "failed check encrypted config file existence",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check encrypted config file existence error",
        "classDescription": "class contained all basic information/functinality of a failed check encrypted config file existence error"
    }

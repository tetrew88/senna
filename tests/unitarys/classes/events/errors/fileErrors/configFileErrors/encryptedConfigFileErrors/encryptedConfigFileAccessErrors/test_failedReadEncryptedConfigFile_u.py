"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileAccessErrors.failedReadEncryptedConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedReadEncryptedConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedReadEncryptedConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedReadEncryptedConfigFile
    target = EncryptedConfigFileTarget()
    mothers = (FailedReadEncryptedFile, FailedReadConfigFile, EncryptedConfigFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "encryptedConfigFileAccessError",
        "event": "failed read encrypted config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed read encrypted config file error",
        "classDescription": "class contained all basic information/functinality of a failed read encrypted config file error"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileAccessErrors.failedInspectEncryptedConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectEncryptedConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectEncryptedConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectEncryptedConfigFile
    target = EncryptedConfigFileTarget()
    mothers = (FailedInspectEncryptedFile, FailedInspectConfigFile, EncryptedConfigFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "encryptedConfigFileAccessError",
        "event": "failed inspect encrypted config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect encrypted config file error",
        "classDescription": "class contained all basic information/functinality of a failed inspect encrypted config file error"
    }

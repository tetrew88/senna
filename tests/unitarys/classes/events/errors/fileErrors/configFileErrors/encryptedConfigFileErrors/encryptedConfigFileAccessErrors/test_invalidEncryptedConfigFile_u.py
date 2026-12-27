"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileAccessErrors.invalidEncryptedConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_invalidEncryptedConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InvalidEncryptedConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InvalidEncryptedConfigFile
    target = EncryptedConfigFileTarget()
    mothers = (InvalidConfigFile, EncryptedConfigFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "encryptedConfigFileAccessError",
        "event": "invalid encrypted config file",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of invalid encrypted config file error",
        "classDescription": "class contained all basic information/functinality of a invalid encrypted config file error"
    }

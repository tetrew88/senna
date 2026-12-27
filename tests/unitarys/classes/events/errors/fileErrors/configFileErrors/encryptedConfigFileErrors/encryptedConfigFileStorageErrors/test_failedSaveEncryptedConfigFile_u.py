"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileStorageErrors.failedSaveEncryptedConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveEncryptedConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveEncryptedConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveEncryptedConfigFile
    target = EncryptedConfigFileTarget()
    mothers = (FailedSaveEncryptedFile, FailedSaveConfigFile, EncryptedConfigFileStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "encryptedConfigFileStorageError",
        "event": "failed save encrypted config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save encrypted config file error",
        "classDescription": "class contained all basic information/functinality of a failed save encrypted config file error"
    }

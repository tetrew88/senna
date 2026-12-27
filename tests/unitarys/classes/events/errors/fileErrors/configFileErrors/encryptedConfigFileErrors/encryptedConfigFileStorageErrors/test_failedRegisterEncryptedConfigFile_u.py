"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileStorageErrors.failedRegisterEncryptedConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterEncryptedConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterEncryptedConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterEncryptedConfigFile
    target = EncryptedConfigFileTarget()
    mothers = (FailedRegisterEncryptedFile, FailedRegisterConfigFile, EncryptedConfigFileStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "encryptedConfigFileStorageError",
        "event": "failed register encrypted config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register encrypted config file error",
        "classDescription": "class contained all basic information/functinality of a failed register encrypted config file error"
    }

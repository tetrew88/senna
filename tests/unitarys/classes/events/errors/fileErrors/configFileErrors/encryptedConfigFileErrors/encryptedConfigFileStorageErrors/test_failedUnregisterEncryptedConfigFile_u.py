"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileStorageErrors.failedUnregisterEncryptedConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterEncryptedConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterEncryptedConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterEncryptedConfigFile
    target = EncryptedConfigFileTarget()
    mothers = (FailedUnregisterEncryptedFile, FailedUnregisterConfigFile, EncryptedConfigFileStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "encryptedConfigFileStorageError",
        "event": "failed unregister encrypted config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister encrypted config file error",
        "classDescription": "class contained all basic information/functinality of a failed unregister encrypted config file error"
    }

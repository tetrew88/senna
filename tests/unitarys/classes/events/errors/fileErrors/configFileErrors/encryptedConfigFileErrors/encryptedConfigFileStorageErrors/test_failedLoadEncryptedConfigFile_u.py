"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileStorageErrors.failedLoadEncryptedConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadEncryptedConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadEncryptedConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadEncryptedConfigFile
    target = EncryptedConfigFileTarget()
    mothers = (FailedLoadEncryptedFile, FailedLoadConfigFile, EncryptedConfigFileStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "encryptedConfigFileStorageError",
        "event": "failed load encrypted config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load encrypted config file error",
        "classDescription": "class contained all basic information/functinality of a failed load encrypted config file error"
    }

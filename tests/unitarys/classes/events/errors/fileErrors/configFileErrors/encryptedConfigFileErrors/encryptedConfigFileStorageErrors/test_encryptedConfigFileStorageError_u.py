"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileStorageErrors.encryptedConfigFileStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileStorageError
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileStorageError, ConfigFileStorageError, EncryptedConfigFileError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "encryptedConfigFileStorageError",
        "event": "encrypted config file storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of encrypted config file storage error",
        "classDescription": "class contained all basic information/functinality of all encrypted config file storage error of the core"
    }

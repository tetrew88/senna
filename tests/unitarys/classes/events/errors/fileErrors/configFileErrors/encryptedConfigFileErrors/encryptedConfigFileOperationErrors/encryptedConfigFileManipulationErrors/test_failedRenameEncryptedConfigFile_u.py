"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileOperationErrors.encryptedConfigFileManipulationErrors.failedRenameEncryptedConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRenameEncryptedConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRenameEncryptedConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRenameEncryptedConfigFile
    target = EncryptedConfigFileTarget()
    mothers = (FailedRenameEncryptedFile, FailedRenameConfigFile, EncryptedConfigFileManipulationError)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "rename",
        "eventType": "encryptedConfigFileManipulationError",
        "event": "failed rename encrypted config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed rename encrypted config file error",
        "classDescription": "class contained all basic information/functinality of a failed rename encrypted config file error"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileOperationErrors.encryptedConfigFileManipulationErrors.failedCopyEncryptedConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCopyEncryptedConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCopyEncryptedConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCopyEncryptedConfigFile
    target = EncryptedConfigFileTarget()
    mothers = (FailedCopyEncryptedFile, FailedCopyConfigFile, EncryptedConfigFileManipulationError)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "copy",
        "eventType": "encryptedConfigFileManipulationError",
        "event": "failed copy encrypted config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed copy encrypted config file error",
        "classDescription": "class contained all basic information/functinality of a failed copy encrypted config file error"
    }

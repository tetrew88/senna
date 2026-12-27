"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileOperationErrors.encryptedConfigFileManipulationErrors.failedDeleteEncryptedConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeleteEncryptedConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeleteEncryptedConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeleteEncryptedConfigFile
    target = EncryptedConfigFileTarget()
    mothers = (FailedDeleteEncryptedFile, FailedDeleteConfigFile, EncryptedConfigFileManipulationError)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "delete",
        "eventType": "encryptedConfigFileManipulationError",
        "event": "failed delete encrypted config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed delete encrypted config file error",
        "classDescription": "class contained all basic information/functinality of a failed delete encrypted config file error"
    }

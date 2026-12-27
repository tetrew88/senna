"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileOperationErrors.encryptedConfigFileManipulationErrors.failedMoveEncryptedConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedMoveEncryptedConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedMoveEncryptedConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedMoveEncryptedConfigFile
    target = EncryptedConfigFileTarget()
    mothers = (FailedMoveEncryptedFile, FailedMoveConfigFile, EncryptedConfigFileManipulationError)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "move",
        "eventType": "encryptedConfigFileManipulationError",
        "event": "failed move encrypted config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed move encrypted config file error",
        "classDescription": "class contained all basic information/functinality of a failed move encrypted config file error"
    }

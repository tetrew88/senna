"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileOperationErrors.encryptedConfigFileWriteErrors.failedWriteEncryptedConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedWriteEncryptedConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedWriteEncryptedConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedWriteEncryptedConfigFile
    target = EncryptedConfigFileTarget()
    mothers = (FailedWriteEncryptedFile, FailedWriteConfigFile, EncryptedConfigFileWriteError)
    defaultValues = {
        "fileAction": "write",
        "eventType": "encryptedConfigFileWriteError",
        "event": "failed write encrypted config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed write encrypted config file error",
        "classDescription": "class contained all basic information/functinality of a failed write encrypted config file error"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileOperationErrors.encryptedConfigFileWriteErrors.failedAppendEncryptedConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAppendEncryptedConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAppendEncryptedConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAppendEncryptedConfigFile
    target = EncryptedConfigFileTarget()
    mothers = (FailedAppendEncryptedFile, FailedAppendConfigFile, EncryptedConfigFileWriteError)
    defaultValues = {
        "fileAction": "append",
        "eventType": "encryptedConfigFileWriteError",
        "event": "failed append encrypted config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed append encrypted config file error",
        "classDescription": "class contained all basic information/functinality of a failed append encrypted config file error"
    }

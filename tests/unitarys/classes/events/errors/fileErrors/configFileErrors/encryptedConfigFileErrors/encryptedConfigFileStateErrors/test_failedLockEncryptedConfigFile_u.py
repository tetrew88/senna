"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileStateErrors.failedLockEncryptedConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockEncryptedConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockEncryptedConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockEncryptedConfigFile
    target = EncryptedConfigFileTarget()
    mothers = (FailedLockEncryptedFile, FailedLockConfigFile, EncryptedConfigFileStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "encryptedConfigFileStateError",
        "event": "failed lock encrypted config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock encrypted config file error",
        "classDescription": "class contained all basic information/functinality of a failed lock encrypted config file error"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileStateErrors.failedUnlockEncryptedConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockEncryptedConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockEncryptedConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockEncryptedConfigFile
    target = EncryptedConfigFileTarget()
    mothers = (FailedUnlockEncryptedFile, FailedUnlockConfigFile, EncryptedConfigFileStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "encryptedConfigFileStateError",
        "event": "failed unlock encrypted config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock encrypted config file error",
        "classDescription": "class contained all basic information/functinality of a failed unlock encrypted config file error"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileStateErrors.failedDisableEncryptedConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableEncryptedConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableEncryptedConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableEncryptedConfigFile
    target = EncryptedConfigFileTarget()
    mothers = (FailedDisableEncryptedFile, FailedDisableConfigFile, EncryptedConfigFileStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "encryptedConfigFileStateError",
        "event": "failed disable encrypted config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable encrypted config file error",
        "classDescription": "class contained all basic information/functinality of a failed disable encrypted config file error"
    }

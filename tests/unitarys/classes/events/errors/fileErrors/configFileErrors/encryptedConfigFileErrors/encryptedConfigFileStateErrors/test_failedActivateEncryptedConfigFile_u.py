"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileStateErrors.failedActivateEncryptedConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateEncryptedConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateEncryptedConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateEncryptedConfigFile
    target = EncryptedConfigFileTarget()
    mothers = (FailedActivateEncryptedFile, FailedActivateConfigFile, EncryptedConfigFileStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "encryptedConfigFileStateError",
        "event": "failed activate encrypted config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate encrypted config file error",
        "classDescription": "class contained all basic information/functinality of a failed activate encrypted config file error"
    }

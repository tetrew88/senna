"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileLifeCycleErrors.failedCreateEncryptedConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateEncryptedConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateEncryptedConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateEncryptedConfigFile
    target = EncryptedConfigFileTarget()
    mothers = (FailedCreateEncryptedFile, FailedCreateConfigFile, EncryptedConfigFileLifeCycleError)
    defaultValues = {
        "eventType": "encryptedConfigFileLifeCycleError",
        "event": "failed create encrypted config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create encrypted config file error",
        "classDescription": "class contained all basic information/functinality of a failed create encrypted config file error"
    }

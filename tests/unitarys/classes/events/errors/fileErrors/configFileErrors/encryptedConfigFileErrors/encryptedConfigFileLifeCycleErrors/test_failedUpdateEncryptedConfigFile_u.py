"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileLifeCycleErrors.failedUpdateEncryptedConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateEncryptedConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateEncryptedConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateEncryptedConfigFile
    target = EncryptedConfigFileTarget()
    mothers = (FailedUpdateEncryptedFile, FailedUpdateConfigFile, EncryptedConfigFileLifeCycleError)
    defaultValues = {
        "eventType": "encryptedConfigFileLifeCycleError",
        "event": "failed update encrypted config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update encrypted config file error",
        "classDescription": "class contained all basic information/functinality of a failed update encrypted config file error"
    }

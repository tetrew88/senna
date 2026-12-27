"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileLifeCycleErrors.failedInitializeEncryptedConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeEncryptedConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeEncryptedConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeEncryptedConfigFile
    target = EncryptedConfigFileTarget()
    mothers = (FailedInitializeEncryptedFile, FailedInitializeConfigFile, EncryptedConfigFileLifeCycleError)
    defaultValues = {
        "eventType": "encryptedConfigFileLifeCycleError",
        "event": "failed initialize encrypted config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize encrypted config file error",
        "classDescription": "class contained all basic information/functinality of a failed initialize encrypted config file error"
    }

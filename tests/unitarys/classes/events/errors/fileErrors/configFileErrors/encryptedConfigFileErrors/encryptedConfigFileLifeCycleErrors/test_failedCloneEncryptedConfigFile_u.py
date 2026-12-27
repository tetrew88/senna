"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileLifeCycleErrors.failedCloneEncryptedConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneEncryptedConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneEncryptedConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneEncryptedConfigFile
    target = EncryptedConfigFileTarget()
    mothers = (FailedCloneEncryptedFile, FailedCloneConfigFile, EncryptedConfigFileLifeCycleError)
    defaultValues = {
        "eventType": "encryptedConfigFileLifeCycleError",
        "event": "failed clone encrypted config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone encrypted config file error",
        "classDescription": "class contained all basic information/functinality of a failed clone encrypted config file error"
    }

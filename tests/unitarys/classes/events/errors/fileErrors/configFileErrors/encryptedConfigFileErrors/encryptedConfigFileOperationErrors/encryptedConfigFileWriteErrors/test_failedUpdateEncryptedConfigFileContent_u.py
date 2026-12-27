"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileOperationErrors.encryptedConfigFileWriteErrors.failedUpdateEncryptedConfigFileContent import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateEncryptedConfigFileContent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateEncryptedConfigFileContent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateEncryptedConfigFileContent
    target = EncryptedConfigFileTarget()
    mothers = (FailedUpdateConfigFileContent, EncryptedConfigFileWriteError)
    defaultValues = {
        "modifiedKeys": [],
        "fileAction": "update",
        "eventType": "encryptedConfigFileWriteError",
        "event": "failed update encrypted config file content",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update encrypted config file content error",
        "classDescription": "class contained all basic information/functinality of a failed update encrypted config file content error"
    }

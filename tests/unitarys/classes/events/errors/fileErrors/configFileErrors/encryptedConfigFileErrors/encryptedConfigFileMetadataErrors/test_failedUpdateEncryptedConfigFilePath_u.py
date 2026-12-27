"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileMetadataErrors.failedUpdateEncryptedConfigFilePath import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateEncryptedConfigFilePath_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateEncryptedConfigFilePath

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateEncryptedConfigFilePath
    target = EncryptedConfigFileTarget()
    mothers = (FailedUpdateEncryptedFilePath, FailedUpdateConfigFilePath, EncryptedConfigFileMetadataError)
    defaultValues = {
        "metadataField": "filePath",
        "modifiedKeys": ['filePath'],
        "eventType": "encryptedConfigFileMetadataError",
        "event": "failed update encrypted config file path",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update encrypted config file path error",
        "classDescription": "class contained all basic information/functinality of a failed update encrypted config file path error"
    }

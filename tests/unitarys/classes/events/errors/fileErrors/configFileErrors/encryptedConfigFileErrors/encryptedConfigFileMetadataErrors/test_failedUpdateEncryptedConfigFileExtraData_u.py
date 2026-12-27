"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileMetadataErrors.failedUpdateEncryptedConfigFileExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateEncryptedConfigFileExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateEncryptedConfigFileExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateEncryptedConfigFileExtraData
    target = EncryptedConfigFileTarget()
    mothers = (FailedUpdateEncryptedFileExtraData, FailedUpdateConfigFileExtraData, EncryptedConfigFileMetadataError)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "encryptedConfigFileMetadataError",
        "event": "failed update encrypted config file extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update encrypted config file extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update encrypted config file extra data error"
    }

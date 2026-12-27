"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileMetadataErrors.failedUpdateEncryptedConfigFileSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateEncryptedConfigFileSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateEncryptedConfigFileSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateEncryptedConfigFileSourceName
    target = EncryptedConfigFileTarget()
    mothers = (FailedUpdateEncryptedFileSourceName, FailedUpdateConfigFileSourceName, EncryptedConfigFileMetadataError)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "encryptedConfigFileMetadataError",
        "event": "failed update encrypted config file source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update encrypted config file source name error",
        "classDescription": "class contained all basic information/functinality of a failed update encrypted config file source name error"
    }

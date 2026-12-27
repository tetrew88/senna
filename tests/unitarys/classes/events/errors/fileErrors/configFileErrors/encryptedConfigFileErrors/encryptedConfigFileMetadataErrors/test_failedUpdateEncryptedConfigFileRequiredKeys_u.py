"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileMetadataErrors.failedUpdateEncryptedConfigFileRequiredKeys import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateEncryptedConfigFileRequiredKeys_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateEncryptedConfigFileRequiredKeys

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateEncryptedConfigFileRequiredKeys
    target = EncryptedConfigFileTarget()
    mothers = (FailedUpdateConfigFileRequiredKeys, EncryptedConfigFileMetadataError)
    defaultValues = {
        "metadataField": "configRequiredKeys",
        "modifiedKeys": ['configRequiredKeys'],
        "eventType": "encryptedConfigFileMetadataError",
        "event": "failed update encrypted config file required keys",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update encrypted config file required keys error",
        "classDescription": "class contained all basic information/functinality of a failed update encrypted config file required keys error"
    }

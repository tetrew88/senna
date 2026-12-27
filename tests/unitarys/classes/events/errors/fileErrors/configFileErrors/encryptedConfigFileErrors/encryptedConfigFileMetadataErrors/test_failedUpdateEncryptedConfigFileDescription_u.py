"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileMetadataErrors.failedUpdateEncryptedConfigFileDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateEncryptedConfigFileDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateEncryptedConfigFileDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateEncryptedConfigFileDescription
    target = EncryptedConfigFileTarget()
    mothers = (FailedUpdateEncryptedFileDescription, FailedUpdateConfigFileDescription, EncryptedConfigFileMetadataError)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "encryptedConfigFileMetadataError",
        "event": "failed update encrypted config file description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update encrypted config file description error",
        "classDescription": "class contained all basic information/functinality of a failed update encrypted config file description error"
    }

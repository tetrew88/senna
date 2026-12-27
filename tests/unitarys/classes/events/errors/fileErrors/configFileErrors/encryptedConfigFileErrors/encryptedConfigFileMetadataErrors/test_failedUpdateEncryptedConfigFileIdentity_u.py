"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileMetadataErrors.failedUpdateEncryptedConfigFileIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateEncryptedConfigFileIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateEncryptedConfigFileIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateEncryptedConfigFileIdentity
    target = EncryptedConfigFileTarget()
    mothers = (FailedUpdateEncryptedFileIdentity, FailedUpdateConfigFileIdentity, EncryptedConfigFileMetadataError)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "encryptedConfigFileMetadataError",
        "event": "failed update encrypted config file identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update encrypted config file identity error",
        "classDescription": "class contained all basic information/functinality of a failed update encrypted config file identity error"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileMetadataErrors.encryptedConfigFileMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileMetadataError
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileMetadataError, ConfigFileMetadataError, EncryptedConfigFileError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "encryptedConfigFileMetadataError",
        "event": "encrypted config file metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of encrypted config file metadata error",
        "classDescription": "class contained all basic information/functinality of all encrypted config file metadata error of the core"
    }

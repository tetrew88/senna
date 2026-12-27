"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileMetadataEvents.encryptedConfigFilePathUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFilePathUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFilePathUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFilePathUpdated
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFilePathUpdated, ConfigFilePathUpdated, EncryptedConfigFileMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "filePath",
        "eventType": "encryptedConfigFileMetadataEvent",
        "event": "encrypted config file path updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted config file path updated event",
        "classDescription": "class contained all basic information/functinality of an encrypted config file path updated event"
    }

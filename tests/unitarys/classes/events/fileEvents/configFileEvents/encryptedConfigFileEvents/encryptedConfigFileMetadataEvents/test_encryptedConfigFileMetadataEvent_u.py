"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileMetadataEvents.encryptedConfigFileMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileMetadataEvent
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileMetadataEvent, ConfigFileMetadataEvent, EncryptedConfigFileEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "encryptedConfigFileMetadataEvent",
        "event": "encrypted config file metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted config file metadata event",
        "classDescription": "class contained all basic information/functinality of an encrypted config file metadata event"
    }

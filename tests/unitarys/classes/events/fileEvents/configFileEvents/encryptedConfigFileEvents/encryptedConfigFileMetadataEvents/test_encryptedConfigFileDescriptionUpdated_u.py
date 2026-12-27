"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileMetadataEvents.encryptedConfigFileDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileDescriptionUpdated
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileDescriptionUpdated, ConfigFileDescriptionUpdated, EncryptedConfigFileMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "encryptedConfigFileMetadataEvent",
        "event": "encrypted config file description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted config file description updated event",
        "classDescription": "class contained all basic information/functinality of an encrypted config file description updated event"
    }
